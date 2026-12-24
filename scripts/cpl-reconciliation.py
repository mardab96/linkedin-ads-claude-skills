#!/usr/bin/env python3
"""
cpl-reconciliation.py

Deterministic helper for cpl-vs-crm-reconciliation-linkedin-ads.

LinkedIn reports a cost per lead. Sales bins most of those leads. This script
joins each campaign's spend and reported leads to its CRM stage counts and
computes the numbers that actually matter: cost per qualified lead (SQL),
cost per opportunity, and the lead-to-SQL rate, so the comparison is arithmetic
rather than a guess.

SCOPE, stated plainly (the script cannot do this part for you):
  1. The CRM-to-LinkedIn JOIN is upstream work you must do first. Matching
     LinkedIn leads to CRM records (work vs personal email, dedup, UTM or
     lead-id mapping) is not arithmetic and this script does not attempt it.
     It assumes an ALREADY-JOINED table, one row per campaign.
  2. Sales-cycle lag. A campaign younger than your sales cycle has not had time
     to produce SQLs, so its cost per SQL looks artificially terrible. The
     script cannot know launch dates. Either exclude immature campaigns before
     you paste the table, or add an `age_days` column and pass --immature-days N
     so the script excludes them for you.
  3. Unmatched leads. LinkedIn leads that never mapped to a CRM record still sit
     in the `leads` count, so they push CPL DOWN while contributing zero SQLs.
     Add an optional `unmatched_leads` column and the footer quantifies the
     distortion; cost per SQL stays trustworthy, CPL does not.

Input CSV columns (header row required, case-insensitive, extra columns ignored):
    campaign, spend, leads, sql, opportunities
Optional extra columns (used if present): mql, closed_won, unmatched_leads,
    age_days (aliases: days_active, days_since_launch).

Usage:
    python3 cpl-reconciliation.py campaigns.csv
    python3 cpl-reconciliation.py campaigns.csv --sort cost_per_sql
    python3 cpl-reconciliation.py campaigns.csv --immature-days 90

Output: per-campaign reported CPL vs true cost per SQL and per opportunity,
lead-to-SQL rate, and an account roll-up. Ranks where budget produces pipeline
instead of raw form fills.

Arithmetic only. It does not connect to LinkedIn or your CRM, and it does not
decide what "qualified" means. That mapping is yours.
"""
import argparse
import csv
import re
import sys


TOTAL_LABELS = {"total", "totals", "grand total", "account total", "all campaigns"}


def is_total_row(label):
    """True for an export's own totals line. Counting it next to the rows it
    sums would double every figure."""
    folded = label.casefold()
    if folded in TOTAL_LABELS or folded.startswith(("total:", "total of ")):
        print(f"NOTE: totals row left out: {label}", file=sys.stderr)
        return True
    return False


def to_float(value, *, field, row_number, optional=False):
    text = "" if value is None else str(value).strip()
    if text in ("", "-", "n/a", "N/A"):
        if optional:
            return None
        raise ValueError(f"row {row_number}: {field} is blank; a blank is not zero")
    cleaned = text.replace("$", "").replace("%", "").replace(" ", "")
    if field != "spend" and re.fullmatch(r"[1-9]\d{0,2}(\.\d{3})+", cleaned):
        raise ValueError(f"row {row_number}: {field} {text} looks like a whole number with a dot "
                         "between thousands; export it without the dot")
    if "," in cleaned and "." in cleaned:
        if cleaned.rfind(",") > cleaned.rfind("."):
            cleaned = cleaned.replace(".", "").replace(",", ".")
        else:
            cleaned = cleaned.replace(",", "")
    elif "," in cleaned:
        left, right = cleaned.rsplit(",", 1)
        cleaned = left.replace(",", "") + ("." + right if len(right) in (1, 2) else right)
    try:
        number = float(cleaned)
    except ValueError as exc:
        raise ValueError(f"row {row_number}: {field} is not a number") from exc
    if number < 0 or number == float("inf") or number != number:
        raise ValueError(f"row {row_number}: {field} must be finite and non-negative")
    return number

def load_rows(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames is None:
            sys.exit("Empty CSV or missing header row.")
        cols = {name.lower().strip(): name for name in reader.fieldnames}
        required = ["campaign", "spend", "leads", "sql", "opportunities"]
        for col in required:
            if col not in cols:
                sys.exit(f"CSV must include a '{col}' column. Found: {list(cols)}")
        age_col = cols.get("age_days", cols.get("days_active", cols.get("days_since_launch", "")))
        has_age = bool(age_col)
        has_unmatched = "unmatched_leads" in cols
        rows = []
        for row_number, raw in enumerate(reader, start=2):
            campaign = str(raw[cols["campaign"]] or "").strip()
            if not campaign:
                sys.exit(f"row {row_number}: campaign is blank")
            if is_total_row(campaign):
                continue
            try:
                row = {
                    "campaign": campaign,
                    "spend": to_float(raw.get(cols["spend"]), field="spend", row_number=row_number),
                    "leads": to_float(raw.get(cols["leads"]), field="leads", row_number=row_number),
                    "mql": to_float(raw.get(cols.get("mql", "")), field="mql", row_number=row_number, optional=True) or 0.0,
                    "sql": to_float(raw.get(cols["sql"]), field="sql", row_number=row_number),
                    "opps": to_float(raw.get(cols["opportunities"]), field="opportunities", row_number=row_number),
                    "won": to_float(raw.get(cols.get("closed_won", "")), field="closed_won", row_number=row_number, optional=True) or 0.0,
                    "unmatched": to_float(raw.get(cols.get("unmatched_leads", "")), field="unmatched_leads", row_number=row_number, optional=True) or 0.0,
                    "age_days": to_float(raw.get(age_col), field="age_days", row_number=row_number, optional=True) if has_age else None,
                }
            except ValueError as exc:
                sys.exit(str(exc))
            if row["sql"] > row["leads"]:
                sys.exit(f"row {row_number}: sql ({row['sql']:g}) cannot exceed leads ({row['leads']:g}) for one joined campaign cohort")
            if row["opps"] > row["sql"]:
                sys.exit(f"row {row_number}: opportunities ({row['opps']:g}) cannot exceed sql ({row['sql']:g}) for one joined campaign cohort")
            if row["unmatched"] > row["leads"]:
                sys.exit(f"row {row_number}: unmatched_leads cannot exceed leads")
            rows.append(row)
        return rows, has_age, has_unmatched


def money(value):
    return f"${value:,.0f}" if value is not None else "n/a"


def rate(part, whole):
    return (part / whole * 100) if whole else 0.0


def main():
    parser = argparse.ArgumentParser(description="Reconcile LinkedIn CPL against CRM qualified-lead stages.")
    parser.add_argument("csv", help="Path to CSV (campaign, spend, leads, sql, opportunities[, mql, closed_won, unmatched_leads, age_days]).")
    parser.add_argument("--sort", default="cost_per_sql",
                        choices=["cost_per_sql", "cost_per_opp", "spend", "lead_to_sql"],
                        help="Sort key for the ranked table (default cost_per_sql).")
    parser.add_argument("--immature-days", type=int, default=0,
                        help="Exclude campaigns with age_days below this threshold (needs an age_days column). Default 0 = keep all.")
    args = parser.parse_args()

    rows, has_age, has_unmatched = load_rows(args.csv)
    if not rows:
        sys.exit("No data rows found.")

    excluded = []
    if args.immature_days > 0:
        if has_age:
            missing_age = [r["campaign"] for r in rows if r["age_days"] is None]
            if missing_age:
                sys.exit("--immature-days needs age_days for every scored campaign; missing: " + ", ".join(missing_age))
            kept = []
            for r in rows:
                if r["age_days"] < args.immature_days:
                    excluded.append(r)
                else:
                    kept.append(r)
            rows = kept
            if not rows:
                sys.exit(f"Every campaign is younger than {args.immature_days} days. Nothing mature to score.")
        else:
            print(f"WARNING: --immature-days {args.immature_days} was set but the CSV has no age_days "
                  "column, so no campaign could be excluded. Filter immature campaigns out yourself "
                  "before trusting cost per SQL.")
            print()

    computed = []
    for r in rows:
        cpl = r["spend"] / r["leads"] if r["leads"] else None
        cost_per_sql = r["spend"] / r["sql"] if r["sql"] else None
        cost_per_opp = r["spend"] / r["opps"] if r["opps"] else None
        lead_to_sql = rate(r["sql"], r["leads"]) if r["leads"] else None
        computed.append({**r, "cpl": cpl, "cost_per_sql": cost_per_sql,
                        "cost_per_opp": cost_per_opp, "lead_to_sql": lead_to_sql})

    sort_key = {"cost_per_sql": lambda x: x["cost_per_sql"] if x["cost_per_sql"] is not None else float("inf"),
                "cost_per_opp": lambda x: x["cost_per_opp"] if x["cost_per_opp"] is not None else float("inf"),
                "spend": lambda x: -x["spend"],
                "lead_to_sql": lambda x: -x["lead_to_sql"] if x["lead_to_sql"] is not None else float("inf")}[args.sort]
    computed.sort(key=sort_key)

    t_spend = sum(r["spend"] for r in rows)
    t_leads = sum(r["leads"] for r in rows)
    t_sql = sum(r["sql"] for r in rows)
    t_opps = sum(r["opps"] for r in rows)
    t_unmatched = sum(r["unmatched"] for r in rows)

    print("CPL vs CRM reconciliation")
    print("=" * 78)
    print(f"{'campaign':<22}{'spend':>9}{'leads':>7}{'CPL':>8}{'SQL':>5}{'$/SQL':>9}{'L>SQL':>7}{'$/opp':>9}")
    print("-" * 78)
    for r in computed:
        lead_rate = f"{r['lead_to_sql']:>6.0f}%" if r["lead_to_sql"] is not None else "    n/a"
        print(f"{r['campaign'][:21]:<22}{money(r['spend']):>9}{int(r['leads']):>7}"
              f"{money(r['cpl']):>8}{int(r['sql']):>5}{money(r['cost_per_sql']):>9}"
              f"{lead_rate:>7}{money(r['cost_per_opp']):>9}")
    print("-" * 78)
    acct_cpl = t_spend / t_leads if t_leads else None
    acct_sql = t_spend / t_sql if t_sql else None
    acct_opp = t_spend / t_opps if t_opps else None
    account_rate = rate(t_sql, t_leads) if t_leads else None
    account_rate_text = f"{account_rate:>6.0f}%" if account_rate is not None else "    n/a"
    print(f"{'ACCOUNT':<22}{money(t_spend):>9}{int(t_leads):>7}{money(acct_cpl):>8}"
          f"{int(t_sql):>5}{money(acct_sql):>9}{account_rate_text:>7}{money(acct_opp):>9}")
    print()

    if excluded:
        print(f"Excluded as immature (age_days < {args.immature_days}), not scored above:")
        for r in excluded:
            print(f"  - {r['campaign']} (age {int(r['age_days'])}d)")
        print()

    print("Reading it: a low reported CPL with a low lead-to-SQL rate is a")
    print("candidate for review, not a budget instruction. Compare mature,")
    print("consistently joined cohorts before making an approved allocation change.")
    print()
    print("Scope reminders (the script cannot verify these for you):")
    print("- Joined table assumed. Matching LinkedIn leads to CRM records (work")
    print("  vs personal email, dedup, UTM or lead-id mapping) is upstream work")
    print("  you do before this runs. Bad joins mean every number below is wrong.")
    if has_age:
        if args.immature_days > 0:
            print(f"- Sales-cycle lag: campaigns under {args.immature_days} days were excluded above.")
        else:
            print("- Sales-cycle lag: an age_days column is present. Pass --immature-days N")
            print("  to drop campaigns too young to have produced SQLs.")
    else:
        print("- Sales-cycle lag: recent campaigns have not had time to produce SQLs,")
        print("  so a fresh campaign looks artificially bad. No age_days column was")
        print("  found, so exclude the immature window yourself, or add age_days and")
        print("  pass --immature-days N.")
    if has_unmatched and t_unmatched > 0:
        matched = t_leads - t_unmatched
        true_cpl = t_spend / matched if matched > 0 else 0.0
        print(f"- Unmatched leads: {int(t_unmatched)} of {int(t_leads)} leads never mapped to a CRM")
        print(f"  record. They pull CPL down ({money(acct_cpl)} shown vs {money(true_cpl)} on matched")
        print("  leads only) while adding zero SQLs. Trust cost per SQL, not CPL.")
    elif not has_unmatched:
        print("- Unmatched leads: no unmatched_leads column, so CPL assumes every lead")
        print("  joined cleanly. Any lead that did not map to CRM inflates CPL vs the")
        print("  true cost per SQL. Add an unmatched_leads column to quantify it.")


if __name__ == "__main__":
    main()
