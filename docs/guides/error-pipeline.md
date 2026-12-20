# From a flag to a counted error

A **flag** says where to look. A **lead** is a possible fault that still needs a decision. A **counted error** has a distinct identity in the error list. A proof, a reader vote and a match on the official page answer different questions. None alone settles all of them.

The diagram follows a flag under the draft standard of 18 December 2026. The running totals below also include earlier decisions.

```mermaid
flowchart TD
  A[Dated texts and law trees] --> B[Mechanical checks]
  B --> C[Ranked flags]
  C --> D[Blind independent reading]
  D --> E[Independent adjudication of leads]
  F[Formal leads] --> D
  E -->|Error| G[Check source and identity]
  E -->|Unresolved| H[Hold]
  E -->|Rejected or intended| I[Do not count]
  C -->|Certified group| G
  G -->|Evidence missing| H
  G -->|Verified| J[Count once]
  J -->|Later disproved| K[Withdraw]
```

## Find and rank

Dated history lets a detector compare a citation with the target's status at the time. A [law tree](law-trees.md) lets it compare labels under the same parent. A repeated label in separate lists need not be a fault. A gap may mark a repeal. We record the detector release, run and text version so the flag can be reproduced.

The queue uses outcomes from earlier independent readings to put more promising flags first. It also includes random picks and selections from less represented groups. A **signal boost** is extra evidence: a later correction touches exactly those words, another authentic edition differs there, or independent checks flag the same span. It can change priority, not the verdict. An amendment may change policy rather than repair a mistake.

## Read and decide

Under the December 2026 protocol, two independent readers examine the words separately. Neither is told who found the flag or how the other voted. Even agreement can leave a lead if context is missing. The [pipeline](../../pipeline/README.md) shows where each step lives in this repository.

For independent adjudication, two fresh independent readers get the same evidence in separate orders: the passage, the other text at issue, official links, dates where known and any formal claim. They see no finder, earlier votes or audit history. Each quotes the decisive words and chooses **error**, **not an error**, **intended property** or **unsure**.

If they disagree or either is unsure, a third reader sees the evidence and both reasons. A decision needs two matching, definite answers. Otherwise the lead stays open. The draft standard calls for a fourth blind reading before individual delivery. A [formal lead](formal-methods.md) does not skip independent adjudication.

## Check the source

The stable provision key identifies the legal unit. The quote key, byte range and hashes identify the exact words in the held file. We check the printed designation, snapshot, date in question and publisher link. A missing effective date is recorded as missing. We cannot infer repeal from a missing annex or a failed search.

The draft requires each item to be checked against the official page, gazette scan, signed original or official correction. An extraction mistake is not a legal error. A slip confined to the official publication is recorded separately. Without verification the item stays on hold under this standard.

## Count once

- **Individual review or certification.** Under the 18 December 2026 draft, a certified group is specific to a detector, kind and country. Register the test before drawing 300 random items. Check them against the official text. At most 1 may be bad. Check every item in a smaller group. Count on this basis only while certification holds. A failed group certifies nothing. Retest when the detector or text changes. Certification replaces individual review, not source identification.
- **Same fault, same key.** Before starting work, look up the error key or the hash of the formal statement. Redirect duplicate reports even across detectors or countries. Repetition in an amendment and a consolidated text counts once unless it represents separate legal acts. A theorem about the fault adds no error.
- **Keep the history.** Record each change of status and its reason. Withdraw a disproved finding and reduce the total. Keep the earlier decision visible in the history.

## What the totals mean

Wider search, 19 December 2026, 05:05:37 UTC:

| Recorded basis | Counted errors |
|---|---:|
| Individually reviewed, including checks on the held copy | 43,319 |
| Certified by kind | 305 |
| Attested by an official register | 805 |
| Certified by proof alone | 0 |
| **Total** | **44,429** |

This is a status count, not a claim that every row has passed the new draft. The same snapshot records 1,471 awaiting an official check, 312 withdrawn and 30 publication errors separately.

The older mechanical search in that snapshot tracked 100,791 possible faults: 74,900 unread, 25,684 read twice, 17,887 confirmed and 10,855 marked published. These labels overlap. They are not additional errors to add to the total, nor stages with a common denominator for [accuracy](accuracy.md).
