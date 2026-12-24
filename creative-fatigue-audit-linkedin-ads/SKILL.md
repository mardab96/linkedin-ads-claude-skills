---
name: creative-fatigue-audit-linkedin-ads
description: Audits ad-level LinkedIn Ads performance for creative fatigue by tracking CTR and engagement decay over time, frequency-driven wear-out, format mix, and rotation gaps. Use when a B2B marketer sees CTR sliding, CPM or CPL creeping up on a stable audience, or wants to know which creatives to refresh, retire, or scale and on what rotation cadence.
---

# Creative Fatigue Audit for LinkedIn Ads

## Use this skill when

A performance marketer running LinkedIn Ads suspects the creative, not the audience or the offer, is the reason results are sliding. LinkedIn creative fatigues fast on small B2B audiences, and the first signal is usually a quiet ad-level CTR slide while spend holds flat. This skill audits per-ad wear and the format mix: which creative is tired, which format is missing, and on what rotation cadence to refresh.

If the issue is the same small audience being over-served rather than a specific ad wearing out (frequency climbing because the audience-to-budget ratio is too tight, reach plateaued near the pool ceiling), use frequency-fatigue-check-linkedin-ads instead. This skill is about which creative and format is tired; that one is about how many times each member is served.

Common user requests:

- "CTR is dropping week over week on this ad but nothing else changed. Is it worn out?"
- "Which of these ads should I refresh, kill, or put more budget behind?"
- "We only run single-image ads. Is the format mix hurting us?"
- "How often should we rotate creative for this campaign?"
- "Two ads are stale but a third holds. Which do I replace and with what format?"

Do not use this skill when:

- The same members are over-served because the audience is too small for the budget (reach plateaued, frequency climbing): use frequency-fatigue-check-linkedin-ads.
- The audience is built wrong (over-narrow, overlapping, stacked facets): use audience-targeting-audit-linkedin-ads.
- Budget is reaching off-ICP members: use demographics-leak-finder-linkedin-ads.
- You need to locate where the leak sits before drilling in: start with wasted-spend-finder-linkedin-ads.

## Required input

Ask for the narrowest set of exports needed for the requested scope. Never infer numbers that are not in the data.

Minimum useful data:

- Ad-level performance export, ideally 30 to 90 days, with enough weekly granularity to see a trend.
- The account or campaign goal (CTR, engagement, cost per lead, cost per qualified lead, or pipeline).
- Audience size per campaign, so fatigue and frequency can be read in context.
- Launch date or first-served date per creative, so age can be measured.

Recommended LinkedIn columns, at ad level and broken out by week where available:

- campaign name and ad name
- ad format (single image, carousel, video, document, thought leader, spotlight)
- cost, impressions, clicks, CTR
- average CPM and average CPC
- reactions, comments, shares, follows, or an engagement rate
- video views and completion, if video
- conversions, leads, cost per lead, conversion rate
- frequency or reach, if exported

If frequency, audience size, or launch dates are missing, say so and mark any age or wear-out read as an assumption rather than a fact.

## Analysis workflow

1. Normalize column names, currency, and dates. Build a weekly time series per ad so decay is visible, not just a single blended average that hides it.
2. Establish each creative's age and cumulative exposure. Combine days live, impressions served, and (where available) frequency against audience size. A 40k audience absorbs far less repetition than a 400k audience before it wears.
3. Chart the trend per ad: week-over-week CTR, engagement rate, CPM, and cost per lead. Fatigue typically shows as CTR and engagement decaying while CPM and cost per lead drift up on the same audience.
4. Separate fatigue from other causes. Rule out audience saturation of a tiny pool, seasonality, tracking breaks, offer or landing changes, and bid or budget shifts before you blame the creative. Name which cause the evidence actually supports.
5. Audit the format mix and rotation. Check how many active formats each audience sees, whether one ad hogs delivery, and how long since the last new creative entered. Document ads and thought leader ads tend to hold engagement longer for B2B, so a single-image-only account is more exposed to fatigue.
6. Classify each creative: scale, hold, refresh, or retire. Rank refresh and retire candidates by wasted or reallocatable spend, not by how tired they look.
7. Recommend a rotation cadence and the next creatives to ship, tied to audience size and burn rate rather than a fixed calendar.

## Decision rules

Use these as starting heuristics that shift by vertical, audience size, and account maturity, never as hard laws.

Refresh or retire a creative when several of these hold together:

- CTR has declined roughly 25 to 40 percent from its first two-week average and keeps sliding.
- Frequency on the served audience is climbing past a comfortable ceiling (a starting heuristic is a frequency in the mid-single digits on a small audience) while CTR falls.
- Cost per lead has risen materially on the same audience and offer, with no tracking or landing change to explain it.
- The creative has been live longer than the account's typical useful life for that format.

Refresh cadence as a starting heuristic: rotate or introduce new creative every 2 to 4 weeks on small B2B audiences, faster on very small pools with high frequency, slower on large audiences with low frequency. Confirm against the actual decay curve rather than the calendar.

Hold and keep watching when the trend is flat or noisy, volume is thin, or the creative still clears the goal despite modest decay.

Do not retire a creative when volume is too low to judge, when a tracking or landing change is the real cause, when it is a deliberate awareness or thought leadership play measured on engagement rather than leads, or when the dip sits inside normal week-to-week noise. When CTR falls but reach has plateaued and frequency is climbing on a small pool, the cause is audience saturation, not per-ad wear, so route to frequency-fatigue-check-linkedin-ads before replacing creatives.

## Output format

Return a concise audit with these sections.

### Executive summary

- Ads analyzed, total ad spend, and the window.
- How many creatives are fatiguing and the reallocatable spend behind them.
- The single most important move this week.
- Main caveat (thin data, missing frequency, tracking doubt).

### Creative status table

For each ad include: ad name, format, days live, spend, CTR trend, engagement trend, cost per lead trend, frequency read, verdict (scale, hold, refresh, retire), confidence, and a one-line reason.

### Rotation and format plan

- Which creatives to ship next and in which formats to broaden the mix.
- A recommended rotation cadence for this account, labeled a starting heuristic.
- What to reallocate from retired creatives.

### Monitoring plan

- Metrics to watch after 7 and 14 days, and the rollback condition if a new creative underperforms the one it replaced.

## Practical example

Illustrative made-up case, not a real account.

A B2B SaaS account spends $12K/month on LinkedIn against a target cost per lead of $90, running three single-image ads to a 38k audience of RevOps leaders. Over 60 days, weekly CTR on the top ad falls from 0.72 percent to 0.41 percent, CPM rises from $58 to $71, and cost per lead drifts from $84 to $128 while the audience, offer, and landing page are unchanged. Reach is still growing on the 38k pool, so this is per-ad wear plus format monotony, not audience saturation. No tracking or offer change explains it either.

Recommended actions: retire the two ads that are more than five weeks live and past a 30 percent CTR decline; keep the newest single image on hold and watch; ship a document ad and a thought leader ad promoting the founder's organic post to broaden the mix and reset engagement; set a rotation cadence of a fresh creative roughly every two to three weeks for this audience size, revisited against the decay curve; reallocate the retired ads' budget behind whichever new format clears the $90 target after 14 days, with a rollback if it lands worse than the ad it replaced.

## Guardrails

- Never call a dip fatigue without ruling out audience saturation, tracking breaks, and offer or landing changes first.
- Every numeric threshold here is a starting heuristic that shifts by vertical, audience size, and account maturity. Say so.
- Do not fabricate frequency, audience size, or launch dates. If they are missing, mark the wear-out read as an assumption.
- Prefer broadening the format mix and refreshing before pausing, since a paused ad and a reset learning phase both cost momentum.
- On thin volume, recommend waiting for data over acting on noise.
