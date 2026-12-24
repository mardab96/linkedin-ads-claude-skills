---
name: demographics-leak-finder-linkedin-ads
description: Reads one LinkedIn Demographics dimension at a time against a stated ICP and quantifies reported spend or clearly labelled delivery-share proxy. Use when the user asks who received delivery, whether the ICP matches it, or which slices need review; it does not prove waste or authorize a budget change.
---

# Demographics Leak Finder for LinkedIn Ads

## Use this skill when

The user wants to know who actually received their LinkedIn budget, not just what a campaign averaged. LinkedIn exposes delivery by job title, job function, seniority, company industry, company size, and company name at a granularity no other major ad platform offers. That breakdown is the single most powerful diagnostic LinkedIn gives a B2B advertiser, and this skill exists to read it against the ICP.

Common user requests:

- "Who is our LinkedIn budget actually reaching?"
- "Our ICP is directors at large software firms, but the leads feel junior. Why?"
- "Break down delivery by seniority and industry against our target."
- "How much of our spend is going to the wrong company sizes?"

Core idea: a campaign can hit its target CPL on average while spending a large share on members who will never buy. Averages hide this. The Demographics report reveals it.

To locate where budget leaks across placements, expansion, and campaigns before zooming into the demographic breakdown, start with `wasted-spend-finder-linkedin-ads`; this skill is the seniority-and-industry deep dive it routes to.

Do not use this skill when:

- The question is how the targeting is built or sized (audience floors, overlap, expansion, ABM match rate), not who received delivery. Route to `audience-targeting-audit-linkedin-ads`.
- You want the account-wide where-is-the-leak sweep first. Route to `wasted-spend-finder-linkedin-ads`.
- You have no Demographics export, only campaign-level totals. This skill needs the demographic breakdown.

## Required input

Ask for what exists. If a required figure is missing, ask for it or mark a labelled assumption. Never invent a demographic split or a delivery share.

Minimum useful data:

- The stated ICP, made explicit: which seniorities qualify (for example director and above), which functions, which industries, and which company-size bands.
- A Campaign Manager Demographics export for one chosen dimension and date range: job title, job function, seniority, company industry, company size, or company name. Do not sum rows from different dimensions; their totals overlap.
- Cost, impressions, clicks, and conversions or leads per slice where the export includes them. If cost is absent, report only impression or click delivery share, clearly labelled; do not convert that proxy into dollars.
- Total campaign spend for the same window only when per-slice reported spend is available.

Recommended exports: the Demographics report per campaign (or account-wide), plus the campaign performance report for totals.

## Analysis workflow

1. **Turn the ICP into an inclusion set.** For each dimension, list the values that qualify as on-ICP and the values that do not. Example: on-ICP seniority = {Director, VP, CXO, Owner}; off-ICP = {Entry, Senior, Manager, Training, Unpaid}. Do this before reading the report so the classification is not reverse-engineered from the data.

2. **Attribute reported delivery to each slice.** Where the export gives cost per demographic row, use it. Where it gives only impressions or clicks, report impression or click delivery share as a proxy—not estimated spend—and name the missing cost.

3. **Compute on-ICP versus off-ICP share per dimension.** For the one selected dimension, calculate the percentage of reported spend or proxy delivery reaching on-ICP versus off-ICP values.

4. **Rank review candidates.** Identify dimensions and specific values taking the most off-ICP reported spend or delivery. A common pattern is heavy delivery to Manager and Entry seniorities, or to industries adjacent to but outside the target, or to companies below the minimum employee count.

5. **Cross-check conversions where available.** If leads or conversions are broken out by demographic, compare where spend goes against where qualified leads come from. Off-ICP slices that also convert may signal the ICP is too narrow rather than the delivery being wrong; name that possibility instead of assuming a leak.

6. **Quantify reallocatable spend.** Sum the off-ICP spend that has no supporting conversion or strategic reason. Express it as an estimated monthly figure and as a share of total spend.

7. **Trace each leak to a lever.** Map every material leak to the setting that would fix it: a seniority or company-size exclusion, an industry exclusion, turning off Audience Expansion or LAN (frequent causes of off-ICP delivery), or tightening the base audience.

8. **Classify each slice** as on-ICP, reallocatable leak, review (converts despite being off-ICP), or insufficient data, and attach the recommended lever to each leak.

## Decision rules

Use these as default heuristics, not hard laws. Every threshold is a starting heuristic that shifts by vertical, audience size, and account maturity. Name any you adjust.

Flag a demographic slice as a **reallocatable leak** when:

- it falls outside the ICP inclusion set,
- it takes a material share of spend (starting heuristic: 10% or more of a campaign's spend on a single off-ICP value, or 25% or more off-ICP in aggregate for a dimension),
- it produces no qualified conversions traceable to it,
- it is not a deliberate secondary audience.

Mark a slice as **review**, not leak, when it is off-ICP but converts, when the export lacks cost data so the spend share is only an impression or click proxy, or when volume is too thin to judge.

Do not treat every off-ICP impression as waste. Some spill is unavoidable because LinkedIn matches on member and company attributes that are not perfectly precise. Judge on concentration and spend share, not on the existence of any off-ICP delivery.

When off-ICP slices convert well and consistently, raise the possibility that the stated ICP is too narrow and recommend a targeting test rather than only an exclusion.

## Output format

### Executive summary

Total spend analysed, estimated on-ICP versus off-ICP spend split, estimated reallocatable spend in currency and as a share, and the single largest leak.

### Delivery-versus-ICP tables

One compact table per dimension (seniority, function, industry, company size, top company names). Each row: value, on-ICP or off-ICP, spend or spend proxy, share, conversions if available, classification, recommended lever. Mark proxy figures clearly.

### Review plan

The suspected off-ICP delivery, evidence, and least-disruptive settings candidates. Any exclusion, expansion change, or budget move remains `approval_needed`; do not call a pool recovered spend before an approved change and a later read.

### Data caveats

State whether cost was reported per slice or estimated from impressions/clicks, and any dimension the export did not include.

## Practical example

Illustrative made-up case, not a real account.

A B2B SaaS account spends roughly $16K/month on LinkedIn, target CPL $190, stated ICP of director-and-above buyers in Software and Financial Services at companies of 500-plus employees. Blended CPL reads $175, so the account looks healthy on the surface.

The Demographics report tells a different story. By seniority, 31% of reported spend reaches Manager and Entry members, outside the director-plus ICP, and those slices produce almost no leads. By company size, 22% of reported spend goes to companies under 200 employees. By industry, an adjacent "IT Services" slice has a 14% impression-share proxy because the export omitted per-slice cost; it is not assigned a spend or CPL.

Possible review pool: about $4,000/month, roughly a quarter of the budget, is reported in off-ICP slices behind a healthy-looking blended CPL. Before any approved change, verify the seniority and company-size classifications, inspect whether Audience Expansion explains adjacent-industry delivery, and compare qualified outcomes. One caveat remains: a small Financial Services slice converts well, so it may be an ICP-definition question rather than a leak.

## Guardrails

- Never state a demographic spend figure that was not in the export; if cost is missing per slice, use an impression or click proxy and label it an estimate every time.
- Do not treat all off-ICP delivery as waste; some spill is structural. Judge on concentration and spend share.
- When off-ICP slices convert well, raise "the ICP may be too narrow" as an alternative to cutting, and recommend a test.
- Prefer reversible exclusions and turning off Audience Expansion or LAN before pausing whole campaigns.
- Treat every threshold as a starting heuristic and name any adjusted for the account's vertical, audience size, or maturity.
