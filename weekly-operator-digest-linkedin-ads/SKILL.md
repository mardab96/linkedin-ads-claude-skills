---
name: weekly-operator-digest-linkedin-ads
description: Produces a recurring weekly LinkedIn Ads readout that serves both the operator who needs per-campaign, per-audience, and per-creative detail with week-over-week movement, and the stakeholder who needs one headline line (spend, qualified leads, cost per qualified lead, trend, one decision). Use when a B2B marketer wants a repeatable Monday readout, a weekly update for a CMO or founder, or a single artifact that covers what changed, what to do next, and what to watch.
---

# Weekly Operator Digest for LinkedIn Ads

## Use this skill when

A performance marketer needs one weekly artifact that works for two readers at once. The operator wants detail: which campaign, audience, and creative moved, and by how much versus last week. The stakeholder (a CMO or founder) wants one line: what we spent, how many qualified leads we got, at what cost, which way the trend points, and the one decision that needs them. A good digest gives both without forcing either to dig.

Common user requests:

- "Send me the weekly LinkedIn readout."
- "I need a Monday update the founder can read in ten seconds and I can act on."
- "What changed this week, what do I do next, what do I watch?"
- "Which seniorities and industries did we drift toward this week?"
- "Turn this week's export into a stakeholder summary plus an operator breakdown."

Do not use this skill when:

- You want a deep single-problem diagnosis rather than a recurring readout: use the matching deep-dive skill (`wasted-spend-finder-linkedin-ads`, `demographics-leak-finder-linkedin-ads`, and so on).
- You are onboarding an unfamiliar account and need an ordered first pass: use `account-triage-linkedin-ads`.
- The question is whether reported leads match CRM-accepted quality: use `cpl-vs-crm-reconciliation-linkedin-ads`.
- You need to decide whether and how to scale budget: use `scaling-planner-linkedin-ads`.

## Required input

Ask for what the readout needs. Do not invent movement or leads that are not in the data.

Minimum useful data:

- This week's LinkedIn export and last week's, so week-over-week movement is real.
- Campaign-level rows: campaign name, cost, impressions, clicks, CTR, average CPC, average CPM, conversions, leads, cost per conversion, cost per lead, conversion rate.
- Ad-level breakdown, so creative movement is visible.
- The account goal and target: cost per qualified lead or pipeline, plus CRM acceptance if available.

Recommended where available:

- Audience-level breakdown, so shifts by segment show up.
- CRM feedback (accepted, qualified leads) so the headline can report qualified leads, not just raw leads.
- Any changes made in-platform during the week (budget, creative, audience, bid), so movement is explainable.

If CRM acceptance is missing, report raw leads and flag that the headline metric is cost per lead, not cost per qualified lead, so the stakeholder is not misled. Never present raw leads as qualified.

## Analysis workflow

1. Compute the account headline first: total spend, qualified leads (or raw leads, clearly labeled), cost per qualified lead joined from the CRM, and the week-over-week trend on each. This is the one line the stakeholder reads.
2. Roll up week-over-week movement per campaign. Flag material moves in spend, cost per lead, conversion rate, and CTR, and separate real signal from small-sample noise.
3. Read the LinkedIn-native levers week over week. Check the demographics and seniority mix for drift toward junior or off-ICP members, the Audience Expansion and LinkedIn Audience Network (LAN) status per campaign and any spend they pulled, frequency on the smallest audiences, and the split between native Lead Gen Form leads and landing-page (Website conversion) leads with how each converts downstream. These are the movements a channel-agnostic digest misses.
4. Drop to audience and creative level for the operator. Identify which audience shifted and which creatives gained or lost delivery, CTR, or cost per lead, so movement has a cause, not just a number.
5. Attribute the change. Tie each material move to something concrete: a budget or bid change, a new or fatiguing creative, an audience edit, an expansion setting toggled, or an external factor. If the cause is unknown, say unknown rather than guessing.
6. Decide the one decision that needs the stakeholder. From all the movement, surface the single highest-leverage choice (scale this, kill that, fix tracking) rather than a menu, and state the recommendation.
7. Write "what to do next" for the operator: a short ranked list of concrete moves for the coming week, each tied to the data that justifies it.
8. Write "what to watch": the two or three metrics or risks (fatigue building, a pool nearing saturation, seniority drift, a tracking doubt) that could change next week's call.

## Decision rules

Use these as starting heuristics that shift by vertical, audience size, deal size, and account maturity.

Flag a move as material, not noise, when it is a meaningful percentage change on enough volume to trust. Thin-volume weeks warrant a wider noise band before you call anything a trend.

Escalate exactly one decision to the stakeholder per digest by default. If several compete, pick the one with the largest effect on cost per qualified lead or pipeline and note the rest in the operator section. A stakeholder asked to make five decisions makes none.

Report qualified leads in the headline when CRM data exists. When it does not, report raw leads and label the headline cost per lead, not cost per qualified lead, so nobody scales on a soft number.

Keep the stakeholder headline to a single line and push all breakdowns into the operator section. The two readers have different tolerances for detail, and mixing them fails both.

Do not manufacture a decision when the week is steady. "Hold, nothing needs you, here is what we watch" is a valid and honest headline.

## Output format

Two clearly separated layers in one artifact.

### Stakeholder headline (one line, top of the digest)

- Spend, qualified leads (or labeled raw leads), cost per qualified lead, week-over-week trend, and the one decision needed (or "none, holding").

### Operator breakdown

- Week-over-week table by campaign: spend, cost per lead, conversion rate, CTR, and the delta versus last week.
- Audience movement: which segments shifted and why.
- Creative movement: which ads gained or lost, and fatigue signals.

### LinkedIn-native movement

- Demographics and seniority mix shift versus last week, flagging drift toward off-ICP members.
- Audience Expansion and LAN status per campaign and any spend they pulled.
- Frequency on the smallest audiences (saturation risk).
- Native Lead Gen Form versus landing-page lead split, and how each is converting downstream.

### What changed

- A short list of the material moves and their attributed cause.

### What to do next

- A ranked list of concrete actions for the coming week, each tied to its evidence.

### What to watch

- Two or three metrics or risks that could change next week's call.

## Practical example

Illustrative made-up case, not a real account.

A B2B SaaS account spends $3.4K in the week across three campaigns at a target cost per qualified lead of $250. The stakeholder headline reads: "Spend $3.4K (flat), 11 qualified leads (up from 8), cost per qualified lead $309 (down from $388, improving). One decision: approve a 25 percent budget step on the RevOps campaign." The operator breakdown shows the RevOps campaign drove the gain (cost per lead down 22 percent week over week on a fresh document ad), the finance campaign held flat, and a third campaign to a 19k pool slipped (CTR down, frequency climbing, an aging single-image ad).

The LinkedIn-native movement adds context the campaign table hides: the demographics mix on the finance campaign drifted three points toward Manager seniority, Audience Expansion (left on in the third campaign) pulled about $220 at a weak cost per lead, and native Lead Gen Form leads held their acceptance rate while the two landing-page leads have not been worked yet. What changed: the RevOps improvement traces to a new document ad launched Tuesday; the finance flatline is genuinely steady; the third campaign's slip is a mix of early creative fatigue and Audience Expansion spill on a small pool. What to do next: approve the RevOps step increase, ship a replacement creative and turn Audience Expansion off on the fatiguing campaign, hold finance but watch the seniority drift. What to watch: RevOps frequency as budget rises (saturation risk on a 46k pool), the third campaign's cost per lead after the new creative lands, and whether qualified-lead acceptance in the CRM keeps pace with the raw-lead gain rather than lagging it.

## Guardrails

- Never blend the two readers. The stakeholder gets one line; the operator gets the detail. Mixing them fails both.
- Every "material vs noise" threshold here is a starting heuristic that shifts by vertical, audience size, deal size, and account maturity.
- Do not report raw leads as qualified. If CRM acceptance is missing, label the headline cost per lead and flag the gap.
- Attribute movement to a real cause or say the cause is unknown. Do not invent a reason to make the story tidy.
- Surface one decision, not a menu. An honest "holding this week" beats a manufactured action.
