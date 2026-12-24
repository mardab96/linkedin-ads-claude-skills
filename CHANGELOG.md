# Changelog

All notable changes to this pack are documented here. Format follows Keep a
Changelog, loosely.

## [1.1.2] - 2026-12-24

### Fixed

- Both scripts now stop instead of guessing when a count has a dot between thousands, such as `1.234` clicks. Before, they read 1.234 clicks instead of 1234. Export your file without the dot.

## [1.1.1] - 2026-10-12

- 12 worked examples labelled as illustrative.
- Runtime helpers now reject missing or incoherent cohort metrics, preserve unknown costs as `n/a`, require one declared demographic dimension, and label off-ICP dollars as review evidence rather than automatic recoverable spend.

- 2026-12-24: both helpers leave out a `Total` row and say so. Before, it was read as one more campaign or segment, which doubled the account total.

## [1.1.0] - 2026-07-22

### Changed

- Measurement skills now cover the server-side layer, not just the browser
  Insight Tag. `conversion-tracking-audit` adds the LinkedIn Conversions API
  (CAPI) and offline conversion import: dedup keys, match rate, and hashing.
- `cpl-vs-crm-reconciliation` now closes the loop: after diagnosis it feeds
  qualified CRM stages (SQL, opportunity, closed-won with values) back into
  LinkedIn via offline import so bidding optimises toward pipeline, not form
  fills. It also makes the CRM-to-LinkedIn join (email matching, dedup,
  sales-cycle lag) an explicit human-owned step.
- Deterministic helpers hardened. `demographics-leak.py` now falls back to an
  impression or click delivery-share proxy (clearly labeled) when LinkedIn omits
  per-slice cost. `cpl-reconciliation.py` adds `--immature-days`, optional
  `unmatched_leads` handling, and states plainly that the join is upstream work.
- Resolved skill overlap. `frequency-fatigue-check` is now the audience-exposure
  skill and `creative-fatigue-audit` the per-ad wear skill, with mutual routing.
  `wasted-spend-finder` narrowed to a where-is-the-leak entry point that hands
  off deep dives. Added "Do not use this skill when" boundaries and harmonised
  currency and headers across the pack.
- `weekly-operator-digest` gained LinkedIn-native signals (demographics mix
  shift, Audience Expansion and Audience Network status, frequency, form vs
  landing split, CRM-joined cost per qualified lead as the headline).

## [1.0.0] - 2026-07-22

### Added

- 12 LinkedIn Ads Claude Skills across five stages: triage, diagnose, measure,
  optimise, plan and report.
  - Start here: `account-triage-linkedin-ads`.
  - Diagnose: `wasted-spend-finder`, `audience-targeting-audit`,
    `demographics-leak-finder`, `frequency-fatigue-check`.
  - Measure: `conversion-tracking-audit`, `cpl-vs-crm-reconciliation`.
  - Optimise: `bid-budget-sanity-check`, `creative-fatigue-audit`,
    `lead-gen-form-optimizer`.
  - Plan and report: `scaling-planner`, `weekly-operator-digest`.
- Two deterministic helpers: `scripts/cpl-reconciliation.py` and
  `scripts/demographics-leak.py`, with sample data under `examples/sample-data/`.
- Worked examples for the CPL reconciliation, demographics leak, and wasted spend
  skills.
- `references/` output standard, design principles, and per-vertical industry
  notes.
- `scripts/validate-skills.py` structural validator; all 12 skills pass.

### Notes

- Every skill is data-first and human-in-the-loop. Numeric thresholds are starting
  heuristics, except the 300-member audience floor and 50k recommendation, which
  are LinkedIn's own.
