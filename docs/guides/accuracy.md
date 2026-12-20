# Accuracy

We ask two different questions. How often does a counted error turn out to be wrong? How often does the search find errors that others have reported? The figures below concern the whole collection of law we hold.

## Random rechecks of counted errors

Here the **false-positive rate** means the share of decided rechecks in which the counted error was not real. It is not a rate over all detector flags or all correct provisions. An unreadable source is not a successful check.

### Route-weighted recheck · 17 December 2026, 20:27 UTC

This is the largest recheck so far: **2,565** counted errors drawn at random and decided against the official text. Each confirmation route is weighted by its share of the count. The estimate was **1.3%**, with a 95% interval of **1.3%–4.2%**. The interval is conservative because several routes had no bad entries in their sample.

| Route | Share of the count | Decided | Not real |
| --- | ---: | ---: | ---: |
| Older mechanical pipeline | 45.5% | 2,348 | 2.1% |
| Independent reading lanes | 48.2% | 132 | 0.8% |
| Independent adjudication | 2.7% | 19 | 0% |
| Official register | 2.4% | 7 | 0% |
| Certified kinds | 0.9% | 32 | 0% |
| Official page | 0.4% | 27 | 0% |
### List-wide estimate · 17 December 2026, 23:23 UTC

The random audit drew 486 entries and reached decisions on 92. Of those, 6 were not real errors. The reported estimate was **8.25%**, with a reported interval of **2.11%–14.38%**.

Why not just divide 6 by 92? The audit weighted results back to the list by how the error entered the count, the kind of error and the writing system. The 41 groups with decisions represented 85.83% of the list by weight. Groups without decisions and cases that were hard to verify may differ from those checked. The estimate describes that audit, not the current list. It rests on 92 decisions, against 2,565 in the route-weighted recheck above. The two use different weights and samples, so they should not be pooled. Both are reported because neither alone settles the question.

### Separate random draw · 19 December 2026, 04:31 UTC

This check drew 30 distinct keys at random from 40,099 counted keys not previously seen in these checks.

| Outcome | Keys |
| --- | ---: |
| Real error | 8 |
| Not a real error | 0 |
| Could not tell | 7 |
| No source link | 6 |
| Source host skipped | 9 |

Among decided cases the result was **0 of 8**, or **0%** (95% Wilson interval: **0%–32.4%**). The interval reflects the small number of decisions. It does not account for the 22 unresolved or unmeasured entries. This draw and the earlier weighted estimate should not be pooled or read as a trend.

## Recall against outside reports

For an independent recall check, start with distinct, verified errors reported by others within the search scope. For each, ask whether the search had already identified the same fault before seeing the report. Divide the matches by the number of eligible errors in the outside set. Importing a correction from a register does not count as independent discovery. Finding deliberately planted faults tests a detector, not recall against outside reports.

For example, on **19 December 2026, 05:01 UTC**, a numbering check caught planted duplicate labels in 24 of 60 tests in Spain, 39 of 60 in Mexico, 48 of 60 in Czechia and 33 of 60 in Slovakia. The countries were selected, not sampled at random. These results describe that check alone.

As of **19 December 2026**, we have no verified external recall figure to report. Even that comparison would not measure errors missed by everyone. [Pipeline counts](error-pipeline.md) measure volume, not accuracy.
