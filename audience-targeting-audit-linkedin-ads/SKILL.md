---
name: audience-targeting-audit-linkedin-ads
description: Audits LinkedIn Ads targeting setup and delivery to flag undersized audiences, stacked-facet over-narrowing, cross-campaign overlap in the same auction, budget leaking through Audience Expansion and the LinkedIn Audience Network, and weak ABM match rates. Use when the user asks to review targeting, fix over-narrow or overlapping audiences, or clean the audience structure before scaling.
---

# Audience Targeting Audit for LinkedIn Ads

## Use this skill when

The user wants to know whether their LinkedIn targeting is built correctly, whether audiences are the right size, and whether campaigns are competing against each other or leaking spend to off-target members.

Common user requests:

- "Audit our LinkedIn targeting setup."
- "Are our audiences too small or too broad?"
- "Are our campaigns bidding against each other?"
- "Clean up the audience structure before we add budget."

Targeting is where LinkedIn campaigns are won or lost, but delivery to the wrong members is best confirmed in the Demographics report. When the question is "who actually received the budget," route to `demographics-leak-finder-linkedin-ads`. To find where budget leaks across the whole account before drilling into the audience build, start with `wasted-spend-finder-linkedin-ads`. This skill audits how the targeting is built and sized.

Do not use this skill when:

- The question is who actually received the delivery (seniority, industry, company size). Route to `demographics-leak-finder-linkedin-ads`.
- You want the account-wide where-is-the-leak sweep first. Route to `wasted-spend-finder-linkedin-ads`.
- The issue is bid strategy or budget level rather than the audience build. Route to `bid-budget-sanity-check-linkedin-ads`.

## Required input

Ask for what exists. If a required figure is missing, ask for it or mark a labelled assumption. Never fabricate audience sizes or match rates.

Minimum useful data:

- Stated ideal customer profile (ICP): target seniorities, functions, industries, company sizes, and named accounts if ABM is used.
- Per-campaign audience definitions: every targeting facet applied (company industry, size, name, growth; job title, function, seniority, years of experience, skills; member demographics; education; interests; matched audiences).
- The estimated audience size LinkedIn shows for each campaign.
- Whether the Audience Expansion checkbox is on, and whether the LinkedIn Audience Network (LAN) placement is enabled, per campaign.
- Matched-audience details: ABM or contact list upload sizes and their reported match rates; Insight Tag retargeting audiences; lookalikes.

Recommended Campaign Manager exports: campaign settings with full audience definitions, the audience size estimates, matched-audience match rates, and a campaign performance report so weak delivery can be tied to a targeting cause.

## Analysis workflow

1. **Restate the ICP as testable criteria.** Turn the stated ICP into explicit target facets (seniority set, function set, industry set, company-size band, named-account list). Every targeting decision is judged against this, so confirm it before reading a single setting.

2. **Size every audience.** Record the LinkedIn estimated size for each
campaign. A 300-member floor applies to a company-list Matched Audience; do not
apply it as a universal audience rule. Treat a much larger delivery floor as an
account-specific house heuristic and name it as such.

3. **Inspect facet stacking.** Count how many restrictive facets are combined in each audience. Stacking seniority AND skills AND years-of-experience AND interests on top of industry and size commonly over-narrows, starves delivery, and inflates CPMs. Identify which facets are load-bearing for the ICP and which are redundant.

4. **Map cross-campaign overlap.** Compare audience definitions across active campaigns. Where two or more campaigns target substantially the same members, they compete in the same auction, bidding up each other's cost. Note every overlapping pair and the combined spend at risk.

5. **Inspect expansion and network evidence.** Check Audience Expansion and LAN
per campaign, then compare On/Off Network and demographic delivery where
available. Their being on is not itself evidence of off-ICP delivery.

6. **Grade matched audiences.** For ABM and contact-list uploads, check list size and match rate. A low match rate means most of the intended account list is not reachable, so the campaign is effectively targeting a fraction of the plan. Flag lists that need re-uploading or enrichment.

7. **Classify each audience** as clean, over-narrow, over-broad, overlapping, leaking (expansion or LAN), or weak-match, and attach the spend exposed by each issue.

8. **Propose a cleaner structure**, changing the fewest settings that resolve the issue: widen or split over-narrow audiences, separate overlapping campaigns by ICP segment or exclude one from the other, turn off Audience Expansion and LAN where they are not earning their spend, and repair or re-upload weak-match lists.

## Decision rules

Use these as default heuristics, not hard laws. Every threshold is a starting heuristic that shifts by vertical, audience size, and account maturity. Name any you adjust.

Flag an audience as **over-narrow** when its estimated size is too small for
the stated campaign and delivery evidence, or where a company-list Matched
Audience is below its 300-member requirement, or when four or more restrictive
facets are stacked without a clear ICP reason.

Flag **overlap** when two campaigns share a large share of their defined members
and run in parallel; recommend excluding one audience from the other or merging
them, so the account stops bidding against itself.

Flag **expansion or network delivery for review** when Audience Expansion or LAN
is on for a precisely defined ICP audience and the On/Off Network or demographic
evidence shows an inefficient or off-ICP result. Do not default to turning either
off without that evidence.

Flag **weak match** when an ABM or contact list matches only a small fraction of its uploaded rows (starting heuristic: below roughly 50%); recommend enrichment or re-upload before scaling spend behind it.

Do not recommend widening a small audience that is deliberately a tight ABM target; small-by-design is not the same as accidentally under-sized. Confirm intent first.

## Output format

### Executive summary

Number of audiences audited, count by issue type, the spend exposed to targeting problems, and the single highest-priority fix.

### Audience findings table

For each audience: campaign, objective, estimated size, facets applied, issue (over-narrow / over-broad / overlap / expansion leak / weak match / clean), Audience Expansion state, LAN state, spend exposed, confidence, recommended change, reason.

### Overlap map

Each overlapping campaign pair, the shared-member estimate, combined spend at risk, and the deduplication recommendation.

### Recommended target structure

A cleaner proposed structure: which audiences to widen, split, merge, or exclude from each other, and which expansion levers to disable.

## Practical example

Illustrative made-up case, not a real account.

A B2B SaaS account runs five LinkedIn campaigns, stated ICP of VP-and-above buyers in RevOps and Sales functions at 500-plus-employee software companies.

The audit finds two campaigns whose audiences each estimate at 4,200 members because they stack seniority AND a five-skill list AND years-of-experience on top of industry and size. Delivery is thin and CPMs are elevated. Three campaigns overlap heavily: all three target the same VP-plus RevOps segment with only minor industry differences, so they bid against each other on an estimated $6K/month of shared spend. Audience Expansion is on in four of five campaigns, and LAN is enabled account-wide. The ABM list of 1,800 target accounts matches at 41%, so most of the intended account list is unreachable.

Recommended structure: drop the skills and years-of-experience facets from the two over-narrow audiences (raising each above 30k), consolidate the three overlapping RevOps campaigns into one and split by industry only where budget justifies it, turn off Audience Expansion and LAN on the ICP campaigns, and re-upload an enriched ABM list to lift the match rate before adding spend. Estimated spend freed from self-competition and expansion leakage: about $6K to $8K/month, reallocatable to the cleaned audiences.

## Guardrails

- Never state an audience size or match rate that is not in the data; ask for the estimate or mark an assumption.
- Distinguish small-by-design ABM targets from accidentally under-sized audiences before recommending a widen.
- Prefer reversible changes (turn off expansion, add an exclusion) before restructuring campaigns.
- When delivery looks wrong but the cause is unclear, confirm who received the budget with `demographics-leak-finder-linkedin-ads` before blaming the targeting build.
- Treat every threshold as a starting heuristic and name any adjusted for the account's vertical, audience size, or maturity.
