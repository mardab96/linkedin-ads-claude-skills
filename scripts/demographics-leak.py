#!/usr/bin/env python3
"""
demographics-leak.py

Deterministic helper for demographics-leak-finder-linkedin-ads.

LinkedIn's Demographics report breaks delivery down by job title, job function,
seniority, company industry, and company size. This script quantifies how much
budget was delivered to slices that are OFF your stated ICP, so the number is
computed, not eyeballed.

Input CSV columns (header row required, case-insensitive, extra columns ignored):
    segment, spend, impressions, clicks, conversions
`segment` is the demographic label (e.g. "Entry", "Manager", "Healthcare").

You mark which segments are ON-ICP with --icp (comma-separated, case-insensitive
substring match). Everything else is treated as OFF-ICP.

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
    python3 demographics-leak.py report.csv --icp "saas,software,it services"

Output: the active mode, the ICP split (spend or proxy share), and a ranked
table of the biggest off-ICP leaks.

This is arithmetic on the numbers you provide. It does not decide your ICP and
it does not connect to LinkedIn. Thresholds are yours to set.
"""
import argparse
import csv
import sys


def to_float(value):
    if value is None:
        return 0.0
    cleaned = str(value).strip().replace(",", "").replace("$", "").replace("%", "")
    if cleaned in ("", "-", "n/a", "N/A"):
        return 0.0
    try:
        return float(cleaned)
    except ValueError:
        return 0.0


def load_rows(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames is None:
            sys.exit("Empty CSV or missing header row.")
        cols = {name.lower().strip(): name for name in reader.fieldnames}
        if "segment" not in cols:
            sys.exit("CSV must have a 'segment' column.")
        if not ({"spend", "impressions", "clicks"} & set(cols)):
            sys.exit("CSV must have at least one of 'spend', 'impressions', or 'clicks'.")
        rows = []
        for raw in reader:
            rows.append({
                "segment": str(raw[cols["segment"]]).strip(),
                "spend": to_float(raw.get(cols.get("spend", ""), 0)),
                "impressions": to_float(raw.get(cols.get("impressions", ""), 0)),
                "clicks": to_float(raw.get(cols.get("clicks", ""), 0)),
                "conversions": to_float(raw.get(cols.get("conversions", ""), 0)),
            })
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
    parser.add_argument("csv", help="Path to demographics CSV (segment, spend, impressions, clicks, conversions).")
    parser.add_argument("--icp", required=True, help="Comma-separated ON-ICP terms, substring match (e.g. 'director,vp,cxo').")
    parser.add_argument("--top", type=int, default=10, help="How many off-ICP leaks to list (default 10).")
    args = parser.parse_args()

    icp_terms = [t.strip().lower() for t in args.icp.split(",") if t.strip()]
    if not icp_terms:
        sys.exit("Provide at least one --icp term.")

    rows = load_rows(args.csv)
    if not rows:
        sys.exit("No data rows found.")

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
    print(f"ICP terms (on-target):   {', '.join(icp_terms)}")
    if is_proxy:
        print(f"Total {unit} analyzed:  {fmt_metric(mode, total)}")
        print(f"On-ICP {unit}:          {fmt_metric(mode, on_total)}  ({share(on_total):.1f}%)")
        print(f"Off-ICP {unit}:         {fmt_metric(mode, off_total)}  ({share(off_total):.1f}%)  <- off-ICP delivery share")
    else:
        print(f"Total spend analyzed:    {money(total)}")
        print(f"On-ICP spend:            {money(on_total)}  ({share(on_total):.1f}%)")
        print(f"Off-ICP spend:           {money(off_total)}  ({share(off_total):.1f}%)  <- reallocation pool")
    print()

    off_rows.sort(key=lambda r: r[mode], reverse=True)
    metric_header = "spend" if mode == "spend" else unit
    print(f"Top {min(args.top, len(off_rows))} off-ICP leaks by {metric_header}")
    print("-" * 60)
    print(f"{'segment':<28}{metric_header:>12}{'conv':>7}{'CPA':>10}")
    for r in off_rows[:args.top]:
        if mode == "spend":
            cpa = (r["spend"] / r["conversions"]) if r["conversions"] else 0.0
            cpa_str = money(cpa) if r["conversions"] else "no conv"
        else:
            cpa_str = "n/a"
        print(f"{r['segment'][:27]:<28}{fmt_metric(mode, r[mode]):>12}{int(r['conversions']):>7}{cpa_str:>10}")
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
