# Example: CPL vs CRM reconciliation

This is a full worked example for `cpl-vs-crm-reconciliation-linkedin-ads`. It
shows the input you paste, the deterministic script output, and the readout the
skill produces on top of it.

## Input you provide

LinkedIn Campaign Manager gives you spend and leads per campaign. Your CRM gives
you how many of those leads reached each stage. You join them into one table
(`examples/sample-data/campaign_crm_stages.csv`):

| campaign | spend | leads | mql | sql | opportunities | closed_won |
|---|---|---|---|---|---|---|
| ABM-Enterprise-DocAds | 9200 | 84 | 61 | 38 | 12 | 3 |
| Midmarket-LeadGenForm | 7600 | 190 | 88 | 24 | 6 | 1 |
| Retargeting-Website-Conv | 4100 | 52 | 40 | 29 | 11 | 4 |
| Cold-BroadReach-LGF | 6800 | 240 | 70 | 9 | 2 | 0 |
| Thought-Leader-Founder | 3300 | 44 | 31 | 21 | 8 | 2 |

## Run the helper

```bash
python3 scripts/cpl-reconciliation.py examples/sample-data/campaign_crm_stages.csv
```

Output:

```
CPL vs CRM reconciliation
==============================================================================
campaign                  spend  leads     CPL  SQL    $/SQL  L>SQL    $/opp
------------------------------------------------------------------------------
Retargeting-Website-C    $4,100     52     $79   29     $141    56%     $373
Thought-Leader-Founde    $3,300     44     $75   21     $157    48%     $412
ABM-Enterprise-DocAds    $9,200     84    $110   38     $242    45%     $767
Midmarket-LeadGenForm    $7,600    190     $40   24     $317    13%   $1,267
Cold-BroadReach-LGF      $6,800    240     $28    9     $756     4%   $3,400
------------------------------------------------------------------------------
ACCOUNT                 $31,000    610     $51  121     $256    20%     $795

Reading it: a low reported CPL with a low lead-to-SQL rate is the
classic LinkedIn trap. Move budget toward the lowest cost-per-SQL,
not the lowest CPL.

Scope reminders (the script cannot verify these for you):
- Joined table assumed. Matching LinkedIn leads to CRM records (work
  vs personal email, dedup, UTM or lead-id mapping) is upstream work
  you do before this runs. Bad joins mean every number below is wrong.
- Sales-cycle lag: recent campaigns have not had time to produce SQLs,
  so a fresh campaign looks artificially bad. No age_days column was
  found, so exclude the immature window yourself, or add age_days and
  pass --immature-days N.
- Unmatched leads: no unmatched_leads column, so CPL assumes every lead
  joined cleanly. Any lead that did not map to CRM inflates CPL vs the
  true cost per SQL. Add an unmatched_leads column to quantify it.
```

The sample table above uses the minimal columns. The script also reads two
optional columns that make the scope caveats concrete instead of advisory:

- `age_days` (aliases `days_active`, `days_since_launch`) plus `--immature-days N`
  excludes campaigns too young to have produced SQLs and lists them separately,
  so a fresh line cannot drag down the ranking.
- `unmatched_leads` quantifies how far CPL is understated. If, say, 15 of 100
  leads never mapped to a CRM record, the footer prints the true CPL on matched
  leads only and reminds you to trust cost per SQL, not CPL.

## What the skill hands back

### Headline

The account looks healthy on LinkedIn's own metric: blended CPL is $51. On the
metric that pays the bills it is not. Blended cost per qualified lead is $256 and
cost per opportunity is $795, and the ranking by CPL is almost the reverse of the
ranking by cost per SQL.

### The trap, named

`Cold-BroadReach-LGF` has the cheapest leads in the account ($28 CPL) and the
worst pipeline economics ($756 per SQL, 4% lead to SQL, zero closed-won). It is
buying form fills, not buyers. `Midmarket-LeadGenForm` is the second-cheapest CPL
($40) and second-worst cost per SQL ($317). The native Lead Gen Form is inflating
volume and hiding weak intent in both.

### Where the money actually works

`Retargeting-Website-Conv` and `Thought-Leader-Founder` have higher CPLs ($79 and
$75) but the best cost per SQL ($141 and $157) and the best lead-to-SQL rates
(56% and 48%). `ABM-Enterprise-DocAds` is the largest line and sits in the
middle: expensive per SQL ($242) but it produces the most SQLs and opportunities
in absolute terms, so it earns its budget.

### Recommended reallocation (approval-ready, not executed)

1. Cut `Cold-BroadReach-LGF` first. Reallocate its $6,800 toward retargeting and
   the founder thought-leader line, which convert to pipeline 10x better per
   dollar.
2. Put `Midmarket-LeadGenForm` on review. Either add a qualifying custom question
   to the form or move it to the Website conversions objective and a landing
   page, then re-measure lead-to-SQL. (Hand off to
   `lead-gen-form-optimizer-linkedin-ads`.)
3. Hold `ABM-Enterprise-DocAds`. It is expensive per SQL but it is the pipeline
   engine by volume.
4. Scale `Retargeting-Website-Conv` carefully. It has the best economics but the
   smallest audience, so watch frequency as budget rises (hand off to
   `frequency-fatigue-check-linkedin-ads`).

### Caveat carried through

Numbers are illustrative. Recent campaigns have not had a full sales cycle to
produce SQLs, so a fresh campaign will look artificially bad here. Confirm the
window is mature before cutting on cost per SQL. Confidence: medium, gated on the
CRM stage mapping being consistent across campaigns.
