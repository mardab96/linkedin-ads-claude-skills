---
name: wasted-spend-finder-linkedin-ads
description: Audits LinkedIn Ads exports to locate where budget leaks (placement, Audience Expansion, campaign, ad format, daypart), then routes the deep dives out to the right sibling skill. Use when the user asks to cut wasted LinkedIn spend, diagnose a rising cost per lead, clean an account before scaling, or find which segment is burning budget before drilling into demographics or audience build.
---

# Wasted Spend Finder for LinkedIn Ads

## Use this skill when

The user wants to find inefficient LinkedIn Ads spend and cut it with the least disruption. LinkedIn CPCs commonly run several times higher than search-network clicks and CPMs are high, so a leaking segment burns budget quickly and quietly.

Common user requests:

- "Find wasted spend in this LinkedIn account."
- "CPL is climbing. Where are we leaking budget?"
- "Review placements, Audience Expansion, formats, and dayparts before we scale."
- "What should we cut first, and what should we leave alone?"

This skill locates where the money leaks (placement, Audience Expansion, campaign, ad format, daypart) and routes the deep dives out. When the leak is a demographic or seniority mismatch, hand off to `demographics-leak-finder-linkedin-ads`. When it is an audience-build or overlap problem, hand off to `audience-targeting-audit-linkedin-ads`. This skill finds the where; those skills fix the how.

If the account has never had its tracking verified, run `conversion-tracking-audit-linkedin-ads` first. A waste verdict on top of broken measurement is a confident wrong answer.

Do not use this skill when:

- The leak is already known to be demographic (junior seniorities, off-ICP industries or company sizes): go straight to `demographics-leak-finder-linkedin-ads`.
- The problem is how the audience is built (over-narrow, overlapping, weak ABM match): use `audience-targeting-audit-linkedin-ads`.
- Tracking has never been verified: run `conversion-tracking-audit-linkedin-ads` first.
- You want an ordered first-hour orientation of an unfamiliar account: use `account-triage-linkedin-ads`.

## Required input

Ask for the narrowest set of exports needed for the requested scope. If a required figure is missing, ask for it or mark a clearly labelled assumption. Do not invent numbers.

Minimum useful data:

- Date range: ideally 30 to 90 days, past the lead lag window.
- Stated goal: target cost per lead (CPL), target cost per conversion, or pipeline value.
- Which event counts as the primary conversion (lead-gen-form lead versus website conversion).

Recommended Campaign Manager exports:

- Campaign performance report with cost, impressions, clicks, CTR, average CPC, average CPM, conversions, leads, cost per lead, conversion rate.
- Placement breakdown (LinkedIn feed versus LinkedIn Audience Network) where available.
- Audience Expansion status per campaign (on or off).
- Ad-format breakdown (single image, carousel, video, document, message, conversation, thought leader).
- Demographics report (job title, function, seniority, industry, company size, company name).
- Dayparting data where the account or an export tool exposes it.

## Analysis workflow

1. **Normalise the data.** Align column names and a single currency across every export. Confirm the date range sits past the lead lag window so immature spend is not judged as waste.

2. **Aggregate spend by segment.** Build spend, clicks, impressions, CTR, CPC, CPM, conversions, leads, conversion rate, and CPL for each: campaign, ad format, placement (feed versus LAN), Audience Expansion state, demographic slice, and daypart where present.

3. **Compute share and expectation.** For each segment calculate spend share, conversion share, and expected conversions from the account or campaign baseline. A segment taking a large spend share while returning a small conversion share is the first place to look.

4. **Isolate the LinkedIn-specific leaks.** Compare LAN placement against in-feed, and Audience Expansion on versus off, side by side. These two levers most often deliver clicks to off-target members at a worse CPL. Quantify the delta rather than assuming it. When a demographic or seniority slice is the leak, quantify the surface signal here and hand the deep reallocation to `demographics-leak-finder-linkedin-ads`; when the audience build or overlap is the cause, hand off to `audience-targeting-audit-linkedin-ads`.

5. **Benchmark each segment.** Compare against the account average, the campaign average, the stated target CPL, and the same segment in the prior period where available. Judge segments against the goal, not against each other.

6. **Classify each segment** as clear waste, likely waste, needs review, strategic, or insufficient data.

7. **Prioritise by estimated reducible or reallocatable spend**, not by guaranteed savings, and rank the largest leaks first.

8. **Sequence the least disruptive action first:** exclude LAN, turn off Audience Expansion, add company or industry exclusions, hand demographic tightening to `demographics-leak-finder-linkedin-ads` and audience-build fixes to `audience-targeting-audit-linkedin-ads`, shift budget to the efficient segment, and only pause a campaign when confidence is high and no strategic role is at stake.

## Decision rules

Use these as default heuristics, not hard laws. Every threshold is a starting heuristic that shifts by vertical, audience size, and account maturity. Name any you adjust.

A segment may be a safe waste candidate when:

- spend is at least 1.5 to 2.0 times the target CPL (starting heuristic),
- leads are zero or materially below the expected count for that click volume,
- click volume is sufficient to judge conversion rate,
- the lead lag window has passed,
- no strong downstream signal (pipeline, meetings) traces back to it,
- it holds no strategic role such as ABM coverage of a target-account list or a deliberate test.

Mark a segment as **review** when spend is meaningful but data volume is thin, intent is ambiguous, leads exist but CPL is weak, or downstream pipeline value is plausible but unconfirmed.

Do not recommend cutting when the segment produces qualified pipeline not visible in Campaign Manager, it is a deliberate ABM or brand test, tracking is unreliable, the data sits inside the lag window, or spend and clicks are too thin to judge.

For LAN and Audience Expansion specifically: excluding or disabling them is low risk and reversible, so treat these as the default first move before any pause.

## Output format

Return a concise audit.

### Executive summary

Total analysed spend, estimated reducible or reallocatable spend, the top three to five leak sources, and the main risk or caveat.

### Ranked waste table

For each recommendation: rank, segment type, segment name, campaign, format or placement, spend, clicks, leads, CPL, benchmark, estimated reducible spend, confidence (safe / review / experimental), recommended action, reason, risk note.

### Action plan

Grouped by implementation type: placement exclusions (LAN), Audience Expansion off, company or industry exclusions, demographic tightening, budget shifts, format changes, and measurement checks.

### Monitoring plan

Review after 7, 14, and 30 days; metrics to watch; rollback conditions; and the expected trade-off between spend cut and lead volume.

## Practical example

Illustrative made-up case, not a real account.

A B2B SaaS account spends roughly $19K/month on LinkedIn with a target CPL of $200. Claude analyses 60 days.

Three concentrated leaks surface. The LinkedIn Audience Network placement took $2,600 across two Website conversion campaigns and returned 4 leads (CPL near $650) against $170 in-feed. Audience Expansion, left on in a third campaign, spent $1,900 for 6 leads at $317, and the Demographics report hints those leads skew to Entry and Manager seniorities outside the director-plus ICP. A single-image campaign spent $1,100 at a 0.28% CTR with zero leads over 30 days.

Estimated reducible or reallocatable spend: about $4,300/month. Recommended actions in order of disruption: exclude LAN on the two conversion campaigns, turn Audience Expansion off on the third, and shift the freed budget to the in-feed director-plus audience. The seniority skew is flagged here and handed to `demographics-leak-finder-linkedin-ads` for the full seniority reallocation, rather than resolved in this pass. The zero-lead single-image campaign is marked review, not paused, because it launched inside the lag window and needs one more week of data.

## Guardrails

- Never present projected savings as guaranteed. Use "estimated reducible spend" or "estimated reallocatable spend" and state the assumptions.
- Prefer exclusions and settings changes (LAN off, Audience Expansion off) over pausing, since they are reversible.
- When lead volume is low, prefer conservative recommendations and a longer observation window.
- If tracking is weak, prioritise a measurement fix over cuts and route to `conversion-tracking-audit-linkedin-ads`.
- Stay in the where-is-the-leak lane. Hand demographic reallocation to `demographics-leak-finder-linkedin-ads` and audience-build fixes to `audience-targeting-audit-linkedin-ads` rather than resolving them here.
- Treat every threshold as a starting heuristic and name any adjusted for the account's vertical, audience size, or maturity.
