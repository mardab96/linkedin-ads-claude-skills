---
name: bid-budget-sanity-check-linkedin-ads
description: Matches LinkedIn bid strategy (Maximum delivery, Cost cap, Manual) to objective, audience size, conversion volume, and budget, flagging Maximum delivery overspending on expensive members, Cost cap set without enough conversions to stabilize, tiny-audience-plus-big-budget frequency blowups, and budgets too low to exit the learning phase. Use when a LinkedIn campaign spends fast but converts poorly, when choosing or fixing a bid strategy, or when a small audience and a large budget are driving costs up.
---

# Bid and Budget Sanity Check for LinkedIn Ads

## Use this skill when

LinkedIn's bidding punishes mismatches. Maximum delivery will happily pour budget into the most expensive members, Cost cap needs conversion volume it may not have, and a small audience with a big budget inflates frequency and cost. This skill checks whether the bid strategy, budget, audience size, and objective actually fit each other, and returns a corrected setup. It answers whether the setup is internally coherent; if the setup is already sound and the question is whether to add, hold, or cut budget to grow, use `scaling-planner-linkedin-ads` instead.

Common user requests:

- "This campaign spends the daily budget by noon and barely converts. Why?"
- "Should I use Maximum delivery, Cost cap, or Manual here?"
- "My audience is small and costs are climbing. Is the budget too high?"
- "Is my budget high enough to ever leave the learning phase?"

Do not use this skill when:

- The setup is coherent and you want a plan to add or reallocate budget to scale: use `scaling-planner-linkedin-ads`.
- The problem is which audiences are over-served or exhausted: use `frequency-fatigue-check-linkedin-ads`.
- Conversion tracking is unverified: run `conversion-tracking-audit-linkedin-ads` first.
- You need a first-hour orientation of an unfamiliar account: use `account-triage-linkedin-ads`.

## Required input

Ask for the least data that answers the question. If a value is missing, request it or mark an assumption; never invent conversion volumes or CPMs.

Minimum useful data:

- Per campaign: objective, bid strategy (Maximum delivery, Cost cap, or Manual, plus the cap or bid value if set), daily or lifetime budget, and audience size.
- Recent performance: cost, impressions, clicks, CTR, average CPM, average CPC, conversions, leads, cost per conversion, cost per lead, and conversion rate over a defined window.
- Frequency or reach if the account exposes it; otherwise impressions and audience size so it can be estimated.
- The conversion action the campaign optimizes to and roughly how many of those it produces per week.

Confirm the window is stable (no mid-window budget, bid, creative, or targeting change) and that the tracking is trustworthy, because a bid strategy tuned on broken conversion data will chase the wrong signal. If conversion tracking is in doubt, resolve that first with the conversion-tracking audit.

## Analysis workflow

1. Read the current setup. For each campaign, lay out objective, bid strategy and cap or bid, budget, audience size, and weekly conversion count side by side so mismatches surface.
2. Estimate delivery pressure. Compare daily budget to audience size and to CPM. A large budget against a small audience means the same members must absorb the spend, which forces frequency and CPC up. Estimate frequency from impressions over reached members if it is not reported.
3. Check bid-strategy fit. Test whether the chosen strategy suits the conversion volume: Maximum delivery needs guardrails or it buys expensive members; Cost cap needs enough conversions per week to stabilize the cap; Manual needs active management and a sane starting bid versus the auction.
4. Check learning-phase viability. Estimate whether the budget produces enough weekly conversions for the system to learn. Too few conversions per week keeps a campaign perpetually unstable regardless of strategy.
5. Diagnose the failure mode. Attribute poor efficiency to a specific cause: Maximum delivery overspend on high-CPM members, a Cost cap starved of volume, a tiny-audience frequency blowup, or a sub-scale budget that never exits learning.
6. Size the corrected setup. Recommend the bid strategy, budget level, and audience adjustment that fit together, and show the expected effect on frequency, cost per conversion, and stability.
7. Sequence the changes. Change one major lever at a time where possible, and state what to watch after each so cause and effect stay legible.

## Decision rules

Every number here is a starting heuristic that shifts by vertical, audience size, account maturity, and how expensive the target members are.

Maximum delivery fits when the objective is upper funnel or when there is little conversion history and the goal is to gather data, but it needs a budget-and-audience pairing that does not let it overspend on the priciest members. If cost per conversion runs high and frequency is low while CPM is high, Maximum delivery is likely buying expensive inventory; add a cost cap or widen the audience.

Cost cap fits when there is enough conversion volume for the cap to stabilize. A rough starting guardrail is a steady stream of conversions each week (often cited around fifteen-plus, but this moves with vertical and deal cycle); below that the cap thrashes and delivery stalls. If Cost cap under-delivers on thin volume, either widen the audience and budget to feed it or step back to Maximum delivery until volume exists.

Manual bidding fits an operator who will actively manage bids against the auction; unmanaged Manual usually underspends or overpays. Recommend it only when someone owns the daily tuning.

Tiny audience plus large budget is a frequency trap: a small matched audience cannot absorb a big daily budget without repeating impressions, so frequency and CPC climb. Fix it by lowering the budget, widening the audience, or capping frequency, rather than by changing the bid strategy alone.

Budget too low to exit learning is its own failure: if weekly conversions are too few for the system to stabilize, no bid strategy will save it. Either raise the budget to reach learning volume, consolidate fragmented campaigns, or optimize to an earlier, higher-volume conversion event.

Do not re-tune bidding on a window that includes a mid-flight change or on untrustworthy conversion data. Mark those "fix inputs first."

## Output format

Return a sanity-check readout:

### Fit verdict per campaign

For each campaign: does the bid strategy, budget, audience size, and objective fit, and if not, the specific mismatch.

### Diagnosis

The failure mode named with evidence: Maximum delivery overspend, Cost cap under volume, tiny-audience frequency blowup, or sub-learning budget, each tied to the numbers that show it.

### Corrected setup

The recommended bid strategy, budget level, and audience adjustment per campaign, presented as a coherent pairing, with the expected effect on frequency, cost per conversion, and stability.

### Change sequence and monitoring

The order to make changes, what to watch after each (frequency, cost per conversion, delivery stability), a review point, and the rollback condition.

## Practical example

Illustrative made-up case, not a real account.

A B2B SaaS company runs a lead generation campaign to an 11,000-member audience of VPs of Engineering, set to Maximum delivery at $250/day. It spends the full budget early each day, CPM sits near $110, estimated frequency is above 4 per week, cost per lead has climbed to $190, and it produces about 6 leads a week. The diagnosis is twofold: Maximum delivery is buying the most expensive members with no cap, and an 11,000-member audience cannot absorb $250 a day without frequency blowing up, while 6 weekly conversions is too thin for Cost cap to stabilize.

Corrected setup: widen the audience by adding two adjacent senior titles to roughly 30,000 members, cut the daily budget to about $150 so frequency settles under 2.5 per week, and keep Maximum delivery until weekly conversions rise, then move to Cost cap once volume supports it. Change the audience and budget first, watch frequency and cost per lead for a week, then introduce the cap. Roll back the budget cut if lead volume drops without a cost-per-lead improvement.

## Guardrails

- Never recommend a bid strategy without checking whether conversion volume can support it; Cost cap on thin volume fails predictably.
- Treat tiny-audience-plus-big-budget as a frequency and budget problem first, not a bidding problem.
- Do not re-tune bidding on untrustworthy conversion data or on a window with a mid-flight change; fix inputs first.
- Keep every threshold framed as a starting heuristic that shifts by vertical, audience size, member cost, and account maturity.
- Change one major lever at a time where possible, and state the expected trade-off between reach, frequency, and cost.
