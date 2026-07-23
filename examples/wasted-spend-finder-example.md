# Example: Wasted spend finder

A worked example for `wasted-spend-finder-linkedin-ads`. No script here, the skill
reasons over the exports you paste. This shows the shape of a real readout.

## Input you provide

- Campaign performance export, last 60 days.
- Placement breakdown (LinkedIn feed vs LinkedIn Audience Network).
- Whether Audience Expansion is on per campaign.
- Target: cost per qualified lead under $200, primary conversion is Lead Gen Form
  submit reconciled to SQL in the CRM.

Illustrative numbers for one campaign group spending $24,000 over 60 days.

## What the skill hands back

### Executive summary

- Total analyzed spend: $24,000.
- Estimated reallocatable spend: about $5,600 per 60 days.
- Top three leaks: LinkedIn Audience Network placement, Audience Expansion on the
  two largest campaigns, and one always-on campaign serving overnight to a
  low-intent geo.
- Main risk: two of the flagged lines carry assisted conversions, so they are
  marked review, not cut.

### Ranked waste table (top rows)

| rank | segment | spend | leads | cost/lead | benchmark | reallocatable | confidence | action |
|---|---|---|---|---|---|---|---|---|
| 1 | LinkedIn Audience Network placement | 3,200 | 9 | 356 | 200 target | 3,200 | safe | Turn off LAN, feed-only |
| 2 | Audience Expansion (2 campaigns) | 2,900 | 12 | 242 | 200 target | 1,800 | safe | Uncheck Audience Expansion |
| 3 | Overnight delivery, off-geo | 1,100 | 2 | 550 | 200 target | 600 | review | Tighten schedule and geo |
| 4 | Broad seniority in one campaign | 4,400 | 21 | 210 | 200 target | 0 | review | Cross-check in demographics-leak skill |

### Action plan (grouped, least disruptive first)

1. Placement: turn off LinkedIn Audience Network on the group. LAN rarely earns
   its keep for lead gen and is the single cleanest cut here.
2. Audience Expansion: uncheck it on the two largest campaigns. It is quietly
   delivering to adjacent, off-ICP members.
3. Schedule and geo: remove the overnight slot in the off-target region.
4. Do not pause the broad-seniority campaign. Route it to
   `demographics-leak-finder-linkedin-ads` to see whether the managers it reaches
   sit inside target accounts before touching it.

### Monitoring plan

Review at 7, 14, and 30 days. Watch cost per qualified lead, not raw CPL, and
watch total lead volume so a waste cut does not starve pipeline. Rollback
condition: if qualified-lead volume drops more than the spend you removed, the
cut hit strategic reach, not waste.

### Guardrail carried through

Every number above is illustrative. LAN and Audience Expansion are the two levers
that leak most often on LinkedIn, which is why they lead the table, but the
thresholds ($200 target, the 1.5x-target waste line) are starting heuristics you
set from your own qualified-lead economics.
