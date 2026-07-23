# Examples

Real worked examples: the input you paste, the deterministic script output where
a script applies, and the readout the skill produces on top of it. Numbers are
illustrative, the mechanics are real.

| Example | Skill | Script used |
|---|---|---|
| [cpl-vs-crm-reconciliation-example.md](cpl-vs-crm-reconciliation-example.md) | `cpl-vs-crm-reconciliation-linkedin-ads` | `scripts/cpl-reconciliation.py` |
| [demographics-leak-finder-example.md](demographics-leak-finder-example.md) | `demographics-leak-finder-linkedin-ads` | `scripts/demographics-leak.py` |
| [wasted-spend-finder-example.md](wasted-spend-finder-example.md) | `wasted-spend-finder-linkedin-ads` | none (reasoning over exports) |

## Sample data

`sample-data/` holds the CSVs the two scripts run on, so you can reproduce the
output before pointing the scripts at your own exports:

```bash
python3 scripts/cpl-reconciliation.py examples/sample-data/campaign_crm_stages.csv
python3 scripts/demographics-leak.py examples/sample-data/demographics_report.csv --icp "director,vp,cxo,owner"
```

A third file, `sample-data/demographics_report_no_spend.csv`, is the same
demographics slices with the spend column blank. It demonstrates the proxy mode:
when LinkedIn omits per-slice cost, `demographics-leak.py` falls back to an
off-ICP impression-share (or click-share) proxy and labels it as delivery, not
dollars.

```bash
python3 scripts/demographics-leak.py examples/sample-data/demographics_report_no_spend.csv --icp "director,vp,cxo,owner"
```

The sample data is built to show the two failure modes B2B LinkedIn Ads hide
best: the cheapest leads producing the worst pipeline (the CPL trap), and half the
budget delivering to seniorities you never meant to buy (the demographics leak).
