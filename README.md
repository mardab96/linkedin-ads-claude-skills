# 12 Claude Skills for LinkedIn Ads

A pack of 12 production-ready Claude Skills for running rigorous LinkedIn Ads
work: account triage, wasted spend, audience targeting, the demographics leak
that only LinkedIn exposes, frequency and creative fatigue, conversion tracking,
the CPL-versus-CRM reconciliation that separates cheap leads from real pipeline,
bid and budget sanity, native Lead Gen Form optimisation, scaling, and recurring
reporting.

Each skill is a self-contained `SKILL.md` with explicit triggers, required
inputs, an analysis workflow, decision rules, a practical example, output format,
and guardrails. Drop them into Claude and they activate automatically when their
use case matches the conversation. Every skill is data-first and
human-in-the-loop: it reads the exports you give it, tells you when data is
missing, stops at an approval-ready recommendation, and never touches your ad
account.

Full guide: [12 Claude Skills for LinkedIn Ads](https://adlume.co/blog/linkedin-ads-claude-skills/)
explains the workflow behind this pack.

## Why LinkedIn Ads needs its own pack

LinkedIn is not just expensive search with a different logo. Three things make it
its own discipline, and this pack is built around them:

1. **The demographics layer.** LinkedIn shows you delivery by job title,
   seniority, function, company industry, and company size. No other ad platform
   exposes budget waste at that granularity, and almost nobody audits it.
2. **The lead-quality gap.** LinkedIn reports a cheap cost per lead. Sales bins
   most of those leads. The reported number and the pipeline number disagree more
   here than on any other channel, so reconciliation against the CRM is core, not
   optional. The pack covers the whole measurement chain, not just the browser
   Insight Tag: it audits the server-side layer too (the LinkedIn Conversions API
   and offline conversion import), and it closes the loop by feeding qualified CRM
   stages (SQL, opportunity, closed-won with values) back into LinkedIn so bidding
   optimises toward pipeline, not raw form fills.
3. **Small audiences and high costs.** Tiny B2B audiences fatigue fast and CPCs
   run high. Audience Expansion reaches similar audiences, and the LinkedIn
   Audience Network extends delivery to third-party inventory; use
   demographic and On/Off Network evidence before calling either waste.

## What is inside

### Start here

| # | Skill | Folder | Purpose |
|---|-------|--------|---------|
| 1 | Account Triage | `account-triage-linkedin-ads` | Ordered triage of an unfamiliar account; establishes what is broken and which skill to run next |

### Diagnose

| # | Skill | Folder | Purpose |
|---|-------|--------|---------|
| 2 | Wasted Spend Finder | `wasted-spend-finder-linkedin-ads` | Find spend without conversion across campaigns, placements (feed vs LinkedIn Audience Network), Audience Expansion, demographics, and dayparting |
| 3 | Audience Targeting Audit | `audience-targeting-audit-linkedin-ads` | Flag sub-floor and over-narrowed audiences, cross-campaign overlap, expansion and network leakage, weak ABM match rates |
| 4 | Demographics Leak Finder | `demographics-leak-finder-linkedin-ads` | The LinkedIn-unique skill: quantify budget delivered to the wrong seniorities, industries, and company sizes versus your ICP |
| 5 | Frequency Fatigue Check | `frequency-fatigue-check-linkedin-ads` | Track frequency against CTR and CVR decay on small B2B audiences; separate fatigue from weak creative |

### Measure

| # | Skill | Folder | Purpose |
|---|-------|--------|---------|
| 6 | Conversion Tracking Audit | `conversion-tracking-audit-linkedin-ads` | Audit the Insight Tag plus the server-side layer (Conversions API and offline import), duplicate or missing conversions, dedup and match rate, click vs view-through windows, and CRM reconciliation |
| 7 | CPL vs CRM Reconciliation | `cpl-vs-crm-reconciliation-linkedin-ads` | Join LinkedIn leads to CRM stages for true cost per qualified lead and per opportunity, reallocate toward pipeline, then feed qualified stages back into LinkedIn via offline import or CAPI |

### Optimise

| # | Skill | Folder | Purpose |
|---|-------|--------|---------|
| 8 | Bid and Budget Sanity Check | `bid-budget-sanity-check-linkedin-ads` | Match Maximum delivery, Cost cap, or Manual to objective, audience size, conversion volume, and budget |
| 9 | Creative Fatigue Audit | `creative-fatigue-audit-linkedin-ads` | Read ad-level decay and format mix (single image, document, video, thought leader); refresh, retire, or scale |
| 10 | Lead Gen Form Optimizer | `lead-gen-form-optimizer-linkedin-ads` | Decide native form vs landing page, then cut form friction, tied to downstream lead quality |

### Plan and report

| # | Skill | Folder | Purpose |
|---|-------|--------|---------|
| 11 | Scaling Planner | `scaling-planner-linkedin-ads` | Decide where to add budget, hold, reduce, or pause against audience-size ceilings and fatigue |
| 12 | Weekly Operator Digest | `weekly-operator-digest-linkedin-ads` | Recurring readout serving both the operator who needs detail and the stakeholder who needs the headline |

## Suggested order

If the account is new to you, run them in this sequence rather than at random:

1. `account-triage-linkedin-ads` to find out what is actually wrong.
2. Measurement next: `conversion-tracking-audit-linkedin-ads`, then
   `cpl-vs-crm-reconciliation-linkedin-ads`. Optimising on top of a cheap-CPL
   illusion produces confident, wrong answers.
3. Only then the efficiency and targeting skills, then creative, then scaling.

## Deterministic helpers

Two skills lean on numbers you should not eyeball, so the pack ships scripts that
do the arithmetic exactly:

```bash
# True cost per qualified lead per campaign, from LinkedIn + CRM stages
python3 scripts/cpl-reconciliation.py examples/sample-data/campaign_crm_stages.csv

# Off-ICP spend share from a Demographics export
python3 scripts/demographics-leak.py examples/sample-data/demographics_report.csv --icp "director,vp,cxo,owner"
```

Point them at your own exports once you have seen the sample output. See
[`examples/`](examples/) for full worked walkthroughs.

## How to install

### Option A: Claude Code (recommended)

1. Clone or download this repository.
2. Copy the skill folders into your project's `.claude/skills/` directory, or into
   the user-level directory at `~/.claude/skills/`.
3. Start a new Claude Code session. Skills activate automatically when their
   description matches the conversation.

```bash
git clone https://github.com/mardab96/linkedin-ads-claude-skills.git
mkdir -p ~/.claude/skills
cp -r linkedin-ads-claude-skills/*-linkedin-ads ~/.claude/skills/
```

### Option B: Other Claude environments

The skills are plain Markdown with YAML frontmatter and work anywhere Claude can
read files. Paste the relevant `SKILL.md` content into context when you want it.

## How to use

Describe what you want in natural language. Skills self-trigger on the patterns in
their `## Use this skill when` section.

- "We just took over this LinkedIn Ads account, where do we start?" activates
  Account Triage.
- "LinkedIn says our leads are cheap but sales says they are garbage." activates
  CPL vs CRM Reconciliation.
- "Half our budget is going to managers and juniors, show me." activates
  Demographics Leak Finder.
- "Is Audience Expansion or the Audience Network wasting our spend?" activates
  Wasted Spend Finder.

## Bring your data

Every skill is data-first. Provide the actual Campaign Manager exports: campaign
and ad-level performance, the Demographics report, the conversions report, and
your CRM stage counts for the reconciliation skills. Each `SKILL.md` documents
exactly which exports it expects under `## Required input`. For users with a
LinkedIn Ads data connection, skills can read live data; for everyone else, CSV
exports from Campaign Manager work fine.

## A note on thresholds

Numeric thresholds in these skills are starting heuristics, not rules LinkedIn
published. The 300-member floor applies to the relevant company-list Matched
Audience requirement. The 50k figure is a house heuristic, not LinkedIn's
general recommendation. Everything else (waste multiples, fatigue frequency,
cost-per-lead targets) shifts by vertical, offer, sales-cycle length, and
account maturity. Every skill says so and is written to tell you when it
adjusted a threshold and why. Treat any number as a starting point, not as a
promise.

## License and attribution

MIT. Free to use, modify, and redistribute for personal and commercial work. If
you ship something built on these skills, a credit is appreciated, not required.

Built and maintained by [AdLume](https://adlume.co), performance marketing
infrastructure for AI-native agencies.
