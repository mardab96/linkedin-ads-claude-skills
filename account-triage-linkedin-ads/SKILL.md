---
name: account-triage-linkedin-ads
description: Runs a fast, ordered triage of an unfamiliar LinkedIn Ads account, checking measurement before spend, targeting, creative, and structure, then routes to the correct deep-dive skill. Use when the user inherits a LinkedIn Ads account, onboards a new client, asks where to start, or reports that performance slipped without a known cause.
---

# Account Triage for LinkedIn Ads

## Use this skill when

The user needs orientation in a LinkedIn Ads account rather than a deep dive into one known problem. This skill establishes sequence: what to check first, what can wait, and which specialised skill in the pack to run next.

Common user requests:

- "We just took over this LinkedIn Ads account. Where do we start?"
- "CPL climbed and I don't know why."
- "Audit this account." (with no narrower scope given)
- "Client onboarding: what do I look at in the first hour?"
- "Is this account ready to scale, or does it need fixing first?"

Do not use this skill when the user has already named the problem. If they ask specifically about wasted spend, targeting overlap, or a form drop-off, run the matching deep-dive skill directly.

Core principle: optimising on top of broken measurement produces confident wrong answers. Measurement is checked first, always.

## Required input

Triage tolerates incomplete data. Ask for what exists, start with what you get, and name the gaps in the output. If a required number is missing, ask for it or mark a labelled assumption. Never fabricate a metric.

Minimum useful data:

- Account currency and reporting time zone.
- Date range: 90 days preferred, 30 days acceptable.
- Stated business goal: target cost per lead (CPL), pipeline volume, meetings booked, or revenue.
- The stated ideal customer profile (ICP): target seniorities, functions, industries, and company sizes.
- What the previous manager changed recently.

Recommended Campaign Manager exports, in priority order:

1. Campaign performance report, segmented by month.
2. Demographics report (job title, function, seniority, industry, company size, company name).
3. Campaign settings: objective, bid strategy, budget, audience, placements, status.
4. Conversion and lead-gen-form report, including the Insight Tag conversions.
5. Ad-level report with format and creative names.

Required columns where available: campaign, objective, bid strategy, budget, cost, impressions, clicks, CTR, average CPC, average CPM, conversions, leads, cost per lead, conversion rate, and the demographic breakdown fields.

## Analysis workflow

Work in this order and do not skip forward. Each layer invalidates the ones below it if it fails.

1. **Establish the goal and ICP first.** An account without a stated target and ICP cannot be triaged, only described. If either is missing, ask before reading a single metric.

2. **Layer 1, measurement integrity.** Confirm the Insight Tag fires and that conversion and lead events are recording. Compare lead volume trend against click trend; a divergence points at tracking, not delivery. Check whether lead-gen-form leads and website conversions are being double counted. If measurement fails here, stop. The correct output is a measurement fix plan, not an optimisation plan. Route to `conversion-tracking-audit-linkedin-ads`.

3. **Layer 2, spend efficiency.** Rank campaigns by share of spend. Inspect
LinkedIn Audience Network placement and Audience Expansion with On/Off Network
and demographic evidence; neither setting alone proves off-target waste. Route
measured inefficiency to `wasted-spend-finder-linkedin-ads` and
`bid-budget-sanity-check-linkedin-ads`.

4. **Layer 3, targeting and audience.** Check whether a company-list Matched
Audience clears its 300-member requirement, whether a stated house delivery
heuristic is too tight, stacked-facet over-narrowing, and overlap between
campaigns competing in the same auction. Route to
`audience-targeting-audit-linkedin-ads`.

5. **Layer 4, demographic delivery.** Read the Demographics report against the stated ICP. This is LinkedIn's unique lever: find budget delivered to junior seniorities, off-ICP industries, or wrong company sizes. Route to `demographics-leak-finder-linkedin-ads`.

6. **Layer 5, creative and frequency.** Read CTR decay against exposure, then route to one fatigue skill, not both by reflex. If reach has plateaued on a small pool and frequency is climbing (the same members over-served), the cause is audience saturation: route to `frequency-fatigue-check-linkedin-ads`. If a specific ad's CTR and engagement are decaying or the format mix is stale while reach is still growing, the cause is per-ad wear: route to `creative-fatigue-audit-linkedin-ads`. Only fire both when the evidence genuinely shows saturation and per-ad wear at once.

7. **Layer 6, downstream and headroom.** Reconcile reported CPL against CRM lead quality with `cpl-vs-crm-reconciliation-linkedin-ads`, tighten forms with `lead-gen-form-optimizer-linkedin-ads`, and decide fix-versus-scale with `scaling-planner-linkedin-ads`. For an ongoing cadence, hand to `weekly-operator-digest-linkedin-ads`.

## Decision rules

Use these as default heuristics, not hard laws. Every threshold is a starting heuristic that shifts by vertical, audience size, and account maturity. When you adjust one, say which and why.

Classify the account as **fix first, do not scale** when:

- lead or conversion events are missing, duplicated, or recently changed (route: `conversion-tracking-audit-linkedin-ads`);
- a majority of spend runs through LAN or Audience Expansion with no efficiency case (route: `wasted-spend-finder-linkedin-ads`);
- the Demographics report shows a large share of spend on off-ICP seniorities or industries (route: `demographics-leak-finder-linkedin-ads`);
- core audiences sit near the 300 floor or overlap heavily (route: `audience-targeting-audit-linkedin-ads`).

Classify as **scale candidate** when measurement is coherent, spend efficiency and demographic delivery match the ICP, and CTR and frequency are healthy. Route to `scaling-planner-linkedin-ads`.

Classify as **insufficient data** when the account launched recently, lead volume is too low to judge any campaign, or the export is missing cost, lead, or demographic columns. Do not issue a verdict when the goal or ICP is unknown; ask instead.

## Output format

Return a short triage brief. Triage that reads like a full audit defeats its purpose.

### Verdict

One line: fix first / scale candidate / insufficient data, plus the single most important reason.

### What is broken, ranked

For each finding: rank, layer (measurement / spend / targeting / demographics / creative / headroom), finding, evidence (the specific metric, campaign, or setting), severity (blocking / material / minor), confidence (confirmed / likely / needs data).

### Route to next

Name the specific pack skills to run and the order. Triage sequences problems, it does not solve them.

### Data gaps

List what was missing and what conclusion it prevented. Never fill a gap silently with an assumption.

## Practical example

Illustrative made-up case, not a real account.

An agency inherits a B2B SaaS lead-gen account spending roughly $22K/month, stated target CPL $180, ICP of director-and-above buyers at 200-plus-employee software firms.

Layer 1 surfaces the real problem before CPL is even discussed: lead-gen-form leads and website conversions are both firing, so reported conversions are inflated and reported CPL of $118 is understated by roughly a third. No historical conclusion from this account is trustworthy.

Layer 2 shows 34% of spend flowing through the LinkedIn Audience Network at a CPL of $410 against $150 in-feed. Layer 4 shows the Demographics report delivering 28% of impressions to Manager and Entry seniorities, well outside the director-plus ICP.

Verdict: fix first, do not scale. Routed order: `conversion-tracking-audit-linkedin-ads` for the double count, `wasted-spend-finder-linkedin-ads` to exclude LAN, then `demographics-leak-finder-linkedin-ads` to reclaim the junior-seniority spend. The CPL question the client first asked is deferred, because the number they quoted is not real.

## Guardrails

- Never issue a performance verdict on top of unverified lead and conversion tracking. Measurement failure outranks every other finding.
- Never recommend scaling an account that has not passed Layer 1.
- Do not present triage as a full audit. Its job is sequencing, not resolution.
- State the goal and ICP you are triaging against. If either was assumed rather than given, say so.
- Treat every numeric threshold as a starting heuristic, and name any you adjusted for the account's vertical, audience size, or maturity.
