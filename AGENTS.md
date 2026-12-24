# AGENTS.md: LinkedIn Ads performance marketing skills

This repo is a pack of 12 Claude Skills for running LinkedIn Ads work. Each skill
is a self-contained `SKILL.md` under its own folder, following the Agent Skills
standard, so the pack also runs in any other Agent Skills tool.

## How these skills behave

- **Data-first.** Every skill reads what you provide: Campaign Manager exports,
  the Demographics report, conversion data, CRM stage counts. If the data is
  missing, the skill says so and marks an assumption instead of guessing.
- **Human-in-the-loop.** Skills diagnose and recommend. They do not log into the
  ad account, analytics, or the CRM, and they do not change anything live.
- **Honest about limits.** Any threshold inside a skill is a starting heuristic,
  not a rule LinkedIn published. A 300-member floor applies to the relevant
  company-list Matched Audience requirement; a 50k figure is a house heuristic,
  not LinkedIn's general recommendation. Confidence is stated: high, medium,
  low, unknown.
- **Two-number aware.** LinkedIn's reported metric and the pipeline metric
  disagree. Skills carry both and rank on the one tied to revenue.

## How the pack composes

- `account-triage-linkedin-ads` is the entry point. It establishes what is broken
  and routes to the right deep-dive skill. Start there on an unfamiliar account.
- Measurement skills (`conversion-tracking-audit`, `cpl-vs-crm-reconciliation`)
  come before efficiency and scaling skills. Optimising on top of a cheap-CPL
  illusion produces confident, wrong answers.
- Two skills ship deterministic helpers in `scripts/` so the math is exact:
  `cpl-reconciliation.py` and `demographics-leak.py`. Prefer running them over
  eyeballing the numbers.
- `references/` holds the shared output standard and design principles every skill
  follows. `examples/` holds full worked walkthroughs with sample data.

## Where LinkedIn differs from other ad channels

- The Demographics report (job title, seniority, function, company industry and
  size) is LinkedIn's unique waste lever. `demographics-leak-finder` lives there.
- Native Lead Gen Forms inflate volume and hide weak intent. Trust the CRM-joined
  number, not the form-fill count.
- **Measure before judging.** Audience Expansion reaches similar audiences and
  the LinkedIn Audience Network extends delivery to third-party inventory. Neither
  alone proves off-ICP waste: inspect On/Off Network and demographic evidence.
- Small audiences fatigue fast, so frequency and creative rotation matter more
  than on channels with millions of addressable users.

## What not to do

- Do not run a skill without its required input; skip it and label it.
- Do not present a low reported CPL as success without the CRM reconciliation.
- Do not treat off-ICP demographics as an automatic cut list; some seniorities are
  strategic influencers. It is a candidate pool for judgement.
- Do not execute changes to live campaigns, tags, forms, or budgets from these
  skills.
