#!/usr/bin/env python3
"""
demographics-leak.py

Deterministic helper for demographics-leak-finder-linkedin-ads.

LinkedIn's Demographics report breaks delivery down by job title, job function,
seniority, company industry, and company size. This script quantifies how much
budget was delivered to slices that are OFF your stated ICP, so the number is
computed, not eyeballed.

Input CSV columns (header row required, case-insensitive, extra columns ignored):
    dimension, segment, spend, impressions, clicks, conversions
`dimension` identifies one breakdown (for example Job seniority); `segment` is
its label. Do not combine dimensions: select one with `--dimension` when a CSV
contains more than one. You mark ON-ICP labels with --icp (comma-separated,
case-insensitive substring match); all other labels in that one dimension are
reported as OFF-ICP.

Modes (auto-detected, printed at the top of the output):
    spend      - spend column has real numbers. Off-ICP is measured in dollars.
    impressions proxy / clicks proxy - LinkedIn frequently omits per-slice cost
                 in the Demographics view. When every spend cell is zero or
                 blank, the script falls back to off-ICP SHARE of impressions
                 (or clicks if impressions are also missing) and labels the
                 result as a delivery-share proxy, NOT a dollar figure. It never
                 invents a spend number.

Usage:
    python3 demographics-leak.py report.csv --icp "director,vp,cxo,owner"
    python3 demographics-leak.py report.csv --dimension "Job seniority" --icp "director,vp,cxo,owner"

Output: the active mode, the ICP split (spend or proxy share), and a ranked
table of the biggest off-ICP leaks.

This is arithmetic on the numbers you provide. It does not decide your ICP and
it does not connect to LinkedIn. Thresholds are yours to set.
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
        required = ["dimension", "segment"]
        for col in required:
            if col not in cols:
                sys.exit(f"CSV must have a '{col}' column.")
        if not ({"spend", "impressions", "clicks"} & set(cols)):
            sys.exit("CSV must have at least one of 'spend', 'impressions', or 'clicks'.")
        rows = []
        for row_number, raw in enumerate(reader, start=2):
            dimension = str(raw[cols["dimension"]] or "").strip()
            segment = str(raw[cols["segment"]] or "").strip()
            if is_total_row(segment) or is_total_row(dimension):
                continue
            if not dimension or not segment:
                sys.exit(f"row {row_number}: dimension and segment are required")
            try:
                rows.append({
                    "dimension": dimension,
                    "segment": segment,
                    "spend": to_float(raw.get(cols.get("spend", "")), field="spend", row_number=row_number, optional=True),
                    "impressions": to_float(raw.get(cols.get("impressions", "")), field="impressions", row_number=row_number, optional=True),
                    "clicks": to_float(raw.get(cols.get("clicks", "")), field="clicks", row_number=row_number, optional=True),
                    "conversions": to_float(raw.get(cols.get("conversions", "")), field="conversions", row_number=row_number, optional=True),
                })
            except ValueError as exc:
                sys.exit(str(exc))
        for metric in ("spend", "impressions", "clicks"):
            values = [row[metric] for row in rows]
            if any(value is None for value in values) and any(value is not None for value in values):
                sys.exit(f"{metric} is present for only part of the selected export; do not treat missing rows as zero")
            for row in rows:
                row[metric] = row[metric] or 0.0
        return rows


def is_on_icp(segment, icp_terms):
    low = segment.lower()
    return any(term in low for term in icp_terms)


def money(value):
    return f"${value:,.0f}"


def pick_mode(rows):
    """Choose the measurement column. Prefer spend; fall back to a delivery proxy
    when spend is entirely zero/missing. Returns (mode_key, unit_label)."""
    if sum(r["spend"] for r in rows) > 0:
        return "spend", "spend"
    if sum(r["impressions"] for r in rows) > 0:
        return "impressions", "impressions"
    if sum(r["clicks"] for r in rows) > 0:
        return "clicks", "clicks"
    return None, None


def fmt_metric(mode, value):
    if mode == "spend":
        return money(value)
    return f"{int(round(value)):,}"


def main():
    parser = argparse.ArgumentParser(description="Quantify off-ICP delivery from a LinkedIn Demographics export.")
    parser.add_argument("csv", help="Path to one-dimension demographics CSV (dimension, segment, spend, impressions, clicks, conversions).")
    parser.add_argument("--icp", required=True, help="Comma-separated ON-ICP terms, substring match (e.g. 'director,vp,cxo').")
    parser.add_argument("--dimension", help="Required when the CSV contains multiple demographic dimensions; exact case-insensitive dimension name.")
    parser.add_argument("--top", type=int, default=10, help="How many off-ICP leaks to list (default 10).")
    args = parser.parse_args()

    icp_terms = [t.strip().lower() for t in args.icp.split(",") if t.strip()]
    if not icp_terms:
        sys.exit("Provide at least one --icp term.")

    rows = load_rows(args.csv)
    if not rows:
        sys.exit("No data rows found.")

    dimensions = {row["dimension"].casefold(): row["dimension"] for row in rows}
    if args.dimension:
        selected = args.dimension.casefold()
        if selected not in dimensions:
            sys.exit("--dimension did not match an exported dimension. Available: " + ", ".join(sorted(dimensions.values())))
        rows = [row for row in rows if row["dimension"].casefold() == selected]
    elif len(dimensions) > 1:
        sys.exit("CSV contains multiple demographic dimensions. Choose one with --dimension; cross-dimension rows cannot be summed.")

    mode, unit = pick_mode(rows)
    if mode is None:
        sys.exit("Every spend, impressions, and clicks value is zero or blank. Nothing to measure.")
    is_proxy = mode != "spend"

    total = sum(r[mode] for r in rows)
    on_rows = [r for r in rows if is_on_icp(r["segment"], icp_terms)]
    off_rows = [r for r in rows if not is_on_icp(r["segment"], icp_terms)]
    on_total = sum(r[mode] for r in on_rows)
    off_total = sum(r[mode] for r in off_rows)

    def share(part):
        return (part / total * 100) if total else 0.0

    print("Demographics leak summary")
    print("=" * 60)
    if is_proxy:
        print(f"MODE: {unit} proxy (spend column empty; off-ICP shown as {unit}-share, NOT dollars)")
    else:
        print("MODE: spend (per-slice cost present)")
    print(f"Dimension: {rows[0]['dimension']}")
    print(f"ICP terms (on-target):   {', '.join(icp_terms)}")
    if is_proxy:
        print(f"Total {unit} analyzed:  {fmt_metric(mode, total)}")
        print(f"On-ICP {unit}:          {fmt_metric(mode, on_total)}  ({share(on_total):.1f}%)")
        print(f"Off-ICP {unit}:         {fmt_metric(mode, off_total)}  ({share(off_total):.1f}%)  <- off-ICP delivery share")
    else:
        print(f"Total spend analyzed:    {money(total)}")
        print(f"On-ICP spend:            {money(on_total)}  ({share(on_total):.1f}%)")
        print(f"Off-ICP spend:           {money(off_total)}  ({share(off_total):.1f}%)  <- review pool, not automatic reallocation")
    print()

    off_rows.sort(key=lambda r: r[mode], reverse=True)
    metric_header = "spend" if mode == "spend" else unit
    print(f"Top {min(args.top, len(off_rows))} off-ICP leaks by {metric_header}")
    print("-" * 60)
    print(f"{'segment':<28}{metric_header:>12}{'conv':>7}{'CPA':>10}")
    for r in off_rows[:args.top]:
        if mode == "spend" and r["conversions"] is not None:
            cpa = r["spend"] / r["conversions"] if r["conversions"] else None
            cpa_str = money(cpa) if cpa is not None else "no conv"
        else:
            cpa_str = "n/a"
        conversions = f"{r['conversions']:.0f}" if r["conversions"] is not None else "n/a"
        print(f"{r['segment'][:27]:<28}{fmt_metric(mode, r[mode]):>12}{conversions:>7}{cpa_str:>10}")
    print()
    if is_proxy:
        print(f"Note: this is a delivery-share proxy (by {unit}), not a spend number.")
        print("LinkedIn did not report per-slice cost, so off-ICP share is DELIVERY, not")
        print("dollars. A high-impression slice can still be cheap and vice versa.")
        print("Get the spend column (Campaign Manager > export with cost) before")
        print("quoting a reallocatable dollar figure.")
    else:
        print("Note: off-ICP is not automatically waste. Some upper-funnel or")
        print("influencer seniorities are strategic. Treat this pool as the")
        print("candidate list for the demographics-leak-finder skill to judge,")
        print("not a cut list. Numbers are yours; the ICP call is yours.")


if __name__ == "__main__":
    main()
