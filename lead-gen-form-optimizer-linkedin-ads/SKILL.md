---
name: lead-gen-form-optimizer-linkedin-ads
description: Decides between native LinkedIn Lead Gen Forms and a landing page under the Website conversions objective, then optimises the form itself (field count, pre-filled vs custom questions, hidden fields, consent, and thank-you CTA) with an eye on downstream lead quality. Use when a B2B marketer is choosing a lead capture path, sees high form volume but weak sales acceptance, or wants to cut form friction without drowning the pipeline in low-intent leads.
---

# Lead Gen Form Optimizer for LinkedIn Ads

## Use this skill when

A performance marketer is deciding how to capture leads on LinkedIn and how much friction to build in. Native Lead Gen Forms pre-fill from the member's profile and usually lift submit rate, but they often pull lower-intent leads than a landing page. The right answer depends on the offer, the sales motion, and what happens to those leads after they convert.

Common user requests:

- "Native Lead Gen Form or send them to a landing page?"
- "Submit rate is great but sales says the leads are junk. What do I fix?"
- "How many fields should this form have?"
- "Can I route leads by segment straight from the form?"
- "We want a demo, not an ebook download. Does the form still make sense?"

Do not use this skill when:

- The question is whether the reported cost per lead matches CRM-accepted quality: use `cpl-vs-crm-reconciliation-linkedin-ads`.
- The leak is in targeting or delivery, not the form: use `audience-targeting-audit-linkedin-ads` or `demographics-leak-finder-linkedin-ads`.
- You need to find where budget leaks across the account first: use `wasted-spend-finder-linkedin-ads`.
- You need a first-hour orientation of an unfamiliar account: use `account-triage-linkedin-ads`.

## Required input

Ask only for what the requested decision needs. Do not invent conversion or quality numbers.

Minimum useful data:

- The offer and its intent level (gated content, webinar, demo request, trial, contact sales).
- The objective in use or under consideration (Lead generation vs Website conversions).
- The sales motion downstream: who works the lead, how fast, and what counts as a qualified or accepted lead.
- Current form structure if one exists: fields, custom questions, hidden fields, consent, thank-you CTA.

Recommended data where available:

- Form or landing performance: impressions, clicks, cost, leads or conversions, cost per lead, conversion rate.
- Ad-level breakdown, so friction can be read separately from creative.
- CRM feedback on lead quality (accepted, disqualified, sales-qualified, closed) even if only directional.
- Field-level drop-off, if the path is a landing page.

If CRM quality data is missing, say so and treat any quality claim as a hypothesis. This skill pairs with cpl-vs-crm-reconciliation-linkedin-ads, which closes the loop between cost per lead and what the pipeline actually accepts.

## Analysis workflow

1. Anchor on the offer and the sales motion first. A low-commitment content offer and a high-commitment demo request sit at opposite ends and justify different friction. Name where this offer sits before touching form mechanics.
2. Frame the path trade-off explicitly. Native forms lift submit rate through pre-fill and stay in-platform, which suits volume plays and content offers. A landing page under Website conversions adds friction and load steps but qualifies harder and gives you your own analytics and retargeting. State which one the offer and motion favor.
3. Audit the current form field by field. Count fields, flag every field that pre-fill cannot populate (those add real friction), and check whether each field earns its place by being used in routing or qualification downstream.
4. Separate volume from quality. If submit rate is strong but sales acceptance is weak, the fix is usually a qualifying question or a heavier path, not fewer fields. If submit rate is weak, the fix is usually less friction. Read both numbers together, never one alone.
5. Optimise the mechanics: keep pre-filled fields cheap, add at most one or two custom qualifying questions when quality is the problem, use hidden fields to pass campaign, source, or segment into the CRM for routing, confirm consent language matches the offer and region, and make the thank-you CTA carry the next step rather than dead-ending.
6. Decide and sequence the changes. Recommend path (keep native, move to landing, or split test), then the specific form edits, ranked by expected impact on qualified leads rather than raw submits.
7. Define the measurement that proves it. Tie every change to a downstream metric (cost per qualified lead, acceptance rate) not just cost per lead, and set a review window.

## Decision rules

Use these as starting heuristics that shift by vertical, audience size, deal size, and account maturity.

Lean native Lead Gen Form when: the offer is low to mid commitment (content, webinar, guide), you need volume, the sales team can tolerate some low-intent leads, or mobile share is high and landing load is a risk.

Lean landing page and Website conversions when: the offer is high intent (demo, trial, contact sales), lead quality matters more than raw count, you need richer analytics and retargeting, or you want the friction itself to filter.

Field-count starting heuristics: for a content offer, keep it lean and mostly pre-filled (a handful of fields). For a demo or sales request, a few more fields plus one qualifying custom question is reasonable because friction is doing useful filtering. Every non-pre-filled field should justify itself.

Add a qualifying question when volume is healthy but sales acceptance is weak. Remove fields when submit rate is weak and the missing data is not used downstream. Never do both blindly at once.

Do not strip a form to the minimum by reflex. On high-value B2B offers, a little friction protects the pipeline and the sales team's time.

## Output format

Return a concise recommendation with these sections.

### Executive summary

- The offer, its intent level, and the recommended path (native, landing, or split test).
- The one change most likely to lift qualified leads.
- Main caveat (missing CRM quality data, thin volume).

### Path decision

- Native vs landing page, with the reason tied to offer and sales motion.
- The trade-off being accepted (volume vs quality vs analytics).

### Form optimization table

For each field or element: keep, cut, add, or reword, whether it pre-fills, its role (friction, qualification, routing, consent), and the reason.

### Measurement plan

- Downstream metric to judge success (cost per qualified lead, acceptance rate), the review window, and the rollback condition.

## Practical example

Illustrative made-up case, not a real account.

A B2B SaaS account promotes a "book a demo" offer through a native Lead Gen Form with three pre-filled fields and no custom questions. Cost per lead is a healthy $61 and submit rate is strong, but the CRM shows only 18 percent of those leads get accepted by sales and cost per qualified lead is effectively $340. The problem is intent, not friction: pre-fill made it too easy for browsers to submit.

Recommended actions: keep native for now rather than rebuilding a landing page mid-flight, but add one qualifying custom question (team size or current tooling) and a second on timeframe, so the form filters intent; add hidden fields to pass campaign and segment into the CRM so demos route to the right rep instantly; tighten the consent line to match the demo offer; change the thank-you CTA from a generic "thanks" to a calendar link so high-intent leads self-schedule. Judge success on cost per qualified lead and acceptance rate over the next 30 days, not on submit volume, and if acceptance does not improve, split test a Website conversions landing page as the heavier path. Treat the quality read as directional until cpl-vs-crm-reconciliation-linkedin-ads confirms the CRM mapping.

## Guardrails

- Never optimise a form on submit rate alone. A cheaper lead that sales rejects is more expensive, not less.
- Every field-count and threshold here is a starting heuristic that shifts by vertical, deal size, audience size, and account maturity.
- Do not claim a quality problem without CRM evidence. If it is missing, mark the claim a hypothesis and hand off to cpl-vs-crm-reconciliation-linkedin-ads.
- Confirm consent language and data handling match the offer and the region before recommending it live.
- Prefer one deliberate change at a time so you can attribute the effect.
