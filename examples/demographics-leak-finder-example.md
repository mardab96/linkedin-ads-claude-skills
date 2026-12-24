# Example: Demographics leak finder

This is a full worked example for `demographics-leak-finder-linkedin-ads`, the
LinkedIn-unique skill. It shows the Demographics export you paste, the
deterministic script output, and the audit the skill writes on top of it.

## Input you provide

Campaign Manager > your campaign group > Demographics > export by seniority (you
can also run it by job function, company industry, or company size). Save it as
`examples/sample-data/demographics_report.csv`:

| dimension | segment | spend | impressions | clicks | conversions |
|---|---|---|---|---|
| Job seniority | Director | 4200 | 210000 | 940 | 31 |
| Job seniority | VP | 3100 | 155000 | 620 | 22 |
| Job seniority | CXO | 1800 | 90000 | 300 | 11 |
| Job seniority | Owner | 900 | 42000 | 150 | 6 |
| Job seniority | Manager | 5400 | 268000 | 1180 | 14 |
| Job seniority | Senior | 2600 | 140000 | 540 | 7 |
| Job seniority | Entry | 1900 | 120000 | 610 | 2 |
| Job seniority | Training | 1100 | 88000 | 410 | 1 |
| Job seniority | Healthcare | 700 | 52000 | 180 | 1 |

Your stated ICP for this campaign is decision-makers: director and up, plus
company owners.

## Run the helper

```bash
python3 scripts/demographics-leak.py examples/sample-data/demographics_report.csv --icp "director,vp,cxo,owner"
```

Output:

```
Demographics leak summary
============================================================
MODE: spend (per-slice cost present)
Dimension: Job seniority
ICP terms (on-target):   director, vp, cxo, owner
Total spend analyzed:    $21,700
On-ICP spend:            $10,000  (46.1%)
Off-ICP spend:           $11,700  (53.9%)  <- review pool, not automatic reallocation

Top 5 off-ICP leaks by spend
------------------------------------------------------------
segment                            spend   conv       CPA
Manager                           $5,400     14      $386
Senior                            $2,600      7      $371
Entry                             $1,900      2      $950
Training                          $1,100      1    $1,100
Healthcare                          $700      1      $700

Note: off-ICP is not automatically waste. Some upper-funnel or
influencer seniorities are strategic. Treat this pool as the
candidate list for the demographics-leak-finder skill to judge,
not a cut list. Numbers are yours; the ICP call is yours.
```

## When LinkedIn omits per-slice spend (proxy mode)

The Demographics view frequently ships without a per-slice cost column, only
impressions and clicks. Rather than invent a spend number, the script detects
that every spend cell is empty and falls back to an off-ICP DELIVERY-share proxy
by impressions (or clicks if impressions are also missing), and labels it as
such. Run it against a spend-less export
(`examples/sample-data/demographics_report_no_spend.csv`, same slices, spend
column blank):

```bash
python3 scripts/demographics-leak.py examples/sample-data/demographics_report_no_spend.csv --icp "director,vp,cxo,owner"
```

Output:

```
Demographics leak summary
============================================================
MODE: impressions proxy (spend column empty; off-ICP shown as impressions-share, NOT dollars)
Dimension: Job seniority
ICP terms (on-target):   director, vp, cxo, owner
Total impressions analyzed:  1,165,000
On-ICP impressions:          497,000  (42.7%)
Off-ICP impressions:         668,000  (57.3%)  <- off-ICP delivery share

Top 5 off-ICP leaks by impressions
------------------------------------------------------------
segment                      impressions   conv       CPA
Manager                          268,000     14       n/a
Senior                           140,000      7       n/a
Entry                            120,000      2       n/a
Training                          88,000      1       n/a
Healthcare                        52,000      1       n/a

Note: this is a delivery-share proxy (by impressions), not a spend number.
LinkedIn did not report per-slice cost, so off-ICP share is DELIVERY, not
dollars. A high-impression slice can still be cheap and vice versa.
Get the spend column (Campaign Manager > export with cost) before
quoting a reallocatable dollar figure.
```

Notice the share moves (53.9% of spend versus 57.3% of impressions) because
impressions are not dollars. The proxy is directionally useful for spotting an
off-ICP delivery skew, but you cannot quote a reallocatable dollar figure from
it. Pull the spend column before you do.

## What the skill hands back

### Headline

Only 46% of this campaign's spend reached the seniorities you said you were
buying. The other 54% ($11,700) is a review pool: inspect it before any
approved change.

### Read per slice, not as one cut

- `Entry` ($1,900, $950 CPA) and `Training` ($1,100, one conversion): clear leak.
  These seniorities are the classic symptom of Audience Expansion or a job
  function facet that is too broad. Exclude and reallocate.
- `Manager` ($5,400, $386 CPA): the biggest single line and the judgement call.
  In many B2B motions a manager is a real influencer or a champion, not waste.
  Do not cut on ICP label alone. Check whether these managers sit in target
  accounts (cross-reference the company-size and industry cuts) before excluding.
- `Senior` ($2,600, $371 CPA): borderline. Convert at a rate close to your
  director line, so treat as review, not cut.
- `Healthcare` ($700): if healthcare is off-ICP, this is a targeting error in the
  industry facet, small but pure waste.

### Recommended actions (approval-ready, not executed)

1. Exclude the Entry and Training seniorities (or fix the job-function facet that
   is pulling them in). Reclaims about $3,000 at the worst CPAs in the campaign.
2. Add the off-ICP industry exclusion (Healthcare here). Small, clean.
3. Put Manager and Senior on review with a company-level cross-check, not an
   automatic cut. Potentially another $8,000, but only if these members are
   outside target accounts.
4. Re-run this export 2 weeks after the changes to confirm the seniority mix
   shifted toward director-plus.

### Caveat carried through

LinkedIn sometimes omits per-slice cost in the Demographics view and shows only
impressions and clicks. When spend is missing for a slice, the skill switches to
an impression or click share proxy and says so, rather than inventing a spend
number. Off-ICP is a candidate pool, not a verdict. Confidence: medium.
