---
name: scaling-planner-linkedin-ads
description: Plans where to add budget, hold, reduce, or pause on LinkedIn Ads given audience-size ceilings, frequency, and fatigue, then sequences budget step increases that avoid resetting the learning phase and decides between broadening and duplicating audiences. Use when a B2B marketer wants to scale spend, has a campaign that is working and wants more from it, or needs a reallocation and monitoring plan that does not blow up cost per qualified lead.
---

# Scaling Planner for LinkedIn Ads

## Use this skill when

A performance marketer wants to put more money to work on LinkedIn without wrecking efficiency. LinkedIn punishes naive scaling: audiences have hard size ceilings, small pools fatigue as frequency climbs, and jumping budget too fast can re-enter the learning phase and reset delivery. Scaling only pays off on top of clean measurement and known qualified-lead economics. This skill answers whether and how to change budget on a setup that already works; whether the current setup is internally coherent (bid strategy versus audience size, budget, and objective, including the small-audience-plus-big-budget frequency trap) belongs to `bid-budget-sanity-check-linkedin-ads`, and scaling assumes that check has passed.

Common user requests:

- "This campaign is working. How do I scale it?"
- "Can I double the budget or will I break delivery?"
- "The audience is 45k. How much can I realistically push before it saturates?"
- "Should I broaden the audience or duplicate it?"
- "Where do I move budget from and to across the account?"

Do not use this skill when:

- The current bid strategy, budget, and audience are mismatched and you need to fix the setup first: use `bid-budget-sanity-check-linkedin-ads`.
- Measurement or CRM economics are unverified: run `conversion-tracking-audit-linkedin-ads` or `cpl-vs-crm-reconciliation-linkedin-ads` first.
- A single audience is already saturated and over-served: use `frequency-fatigue-check-linkedin-ads`.
- You need a first-hour orientation of an unfamiliar account: use `account-triage-linkedin-ads`.

## Required input

Ask for what the scaling decision needs. Do not assume economics that are not in the data.

Minimum useful data:

- Campaign performance export, 30 to 90 days: cost, impressions, clicks, CTR, CPM, conversions, leads, cost per lead, conversion rate.
- Audience size per campaign, so headroom against the ceiling is real, not guessed.
- Frequency or reach, so fatigue risk can be read before you add spend.
- The true goal metric: cost per qualified lead or pipeline, not just cost per lead, plus the CRM acceptance rate if it exists.
- Current daily or lifetime budgets and bid strategy (Maximum delivery, Cost cap, Manual).

If qualified-lead economics or CRM acceptance are missing, say so and do not scale on cost per lead alone. Confirm measurement is trustworthy (conversion tracking, CRM mapping) before recommending any increase.

## Analysis workflow

1. Verify the foundation before scaling anything. Confirm conversion tracking is clean, the window is mature past conversion lag, and qualified-lead economics are known. If measurement is shaky, the plan is to fix measurement first, not to add budget.
2. Rank campaigns by qualified-lead efficiency, not raw volume or cost per lead. A campaign that produces cheap leads sales rejects is not a scaling candidate.
3. Read headroom per winning campaign. Compare current reach and frequency against audience size. A 45k audience cannot absorb unlimited budget: as spend rises, frequency rises and efficiency decays. Estimate how much more this pool can take before saturation.
4. For each campaign decide add, hold, reduce, or pause. Add where efficiency is strong and headroom exists. Hold where it works but the pool is near its ceiling. Reduce or pause where cost per qualified lead is weak or fatigue is already biting.
5. Plan the increase mechanics. Raise budget in controlled steps rather than large jumps, since a big sudden change can push the campaign back into the learning phase and reset delivery. A gradual step (a starting heuristic is roughly 20 to 30 percent every few days, watched between steps) is safer than doubling overnight.
6. Choose broaden vs duplicate deliberately. Broaden the existing audience (add related titles, functions, or a lookalike) when the pool is near its ceiling and you need more reach. Duplicate when you want to protect a proven setup and test a distinct new audience in parallel. Name the trade-off either way.
7. Write the monitoring plan. Define what you watch between steps, the fatigue and efficiency tripwires, and the rollback if a step degrades cost per qualified lead.

## Decision rules

Use these as starting heuristics that shift by vertical, audience size, deal size, and account maturity.

Add budget when: cost per qualified lead is comfortably under target, frequency is still moderate, the audience has headroom below its ceiling, and creative is not already fatiguing.

Hold when: the campaign performs but reach is a large share of the audience and frequency is climbing. More budget here mostly buys repetition, not new people.

Reduce or pause when: cost per qualified lead is above target, frequency is high on a small pool, or CTR and engagement are decaying without a fresh creative to reset them.

Budget step starting heuristic: increase gradually (roughly 20 to 30 percent every few days) and watch between steps, rather than large jumps that risk re-entering learning. Smaller pools and thinner conversion volume warrant slower steps.

Broaden vs duplicate starting heuristic: broaden when the pool is near saturation and you need reach; duplicate when you want to isolate and test a genuinely new audience without disturbing the proven one.

Do not scale on cost per lead alone, do not push a single small audience indefinitely, and do not stack a budget increase and a creative change in the same move, because you will not know which one moved the number.

## Output format

Return a concise plan with these sections.

### Executive summary

- Total spend today and the proposed spend after the plan.
- Which campaigns scale, hold, reduce, or pause, in one line each.
- The main risk (saturation, fatigue, measurement gap).

### Scaling table

For each campaign: audience size, current reach and frequency, cost per qualified lead vs target, headroom read, verdict (add, hold, reduce, pause), the step size, and broaden vs duplicate call.

### Reallocation plan

- Where budget moves from and to, and the expected effect on blended cost per qualified lead.
- The broaden or duplicate actions with their target audiences.

### Monitoring plan

- What to watch between steps, the tripwires that pause a step, and the rollback condition.

## Practical example

Illustrative made-up case, not a real account.

A B2B SaaS account spends $15K/month across four LinkedIn campaigns at a target cost per qualified lead of $220. One campaign to a 46k audience of finance leaders runs at $165 cost per qualified lead with frequency still moderate and clean CRM acceptance, so it has real headroom. A second campaign to a 22k pool is at $310 with frequency already high, and creative is decaying.

Recommended actions: scale the finance campaign by stepping its daily budget up roughly 25 percent every three to four days, watching cost per qualified lead and frequency between steps, rather than doubling it and risking a learning reset; because that pool will approach saturation within two or three steps, broaden it with adjacent finance titles and a lookalike rather than pushing the same 46k harder; reduce the 22k campaign's budget and refresh its creative before considering any increase; duplicate the winning finance setup against a new operations audience to test expansion without disturbing the proven one; hold the remaining two campaigns. Move the budget freed from the weak campaign into the scaled winner. Watch frequency, CTR, and cost per qualified lead after each step, pause a step if cost per qualified lead rises above $220 for more than a few days, and roll back to the prior budget if it does.

## Guardrails

- Only scale on top of clean measurement and known qualified-lead economics. If either is missing, fix that first.
- Every step size and threshold here is a starting heuristic that shifts by vertical, audience size, deal size, and account maturity.
- Respect audience-size ceilings; a small pool cannot absorb unlimited budget. The small-audience-plus-big-budget frequency trap is diagnosed in `bid-budget-sanity-check-linkedin-ads`; here, treat a near-ceiling pool as hold-or-broaden, not add.
- Increase budgets gradually to avoid re-entering the learning phase, and change one variable at a time so effects stay attributable.
- Do not fabricate frequency, audience size, or acceptance rates. Mark any missing input as an assumption.
