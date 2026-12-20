# A linting or macro entry

A rule or engine for one of three areas. Schema: [linting.schema.json](../../contributions/schema/linting.schema.json). Example: [same_label.py](../../contributions/examples/linting/same_label.py).

| Area | Question | Item in | Output |
|---|---|---|---|
| `bill-impact` | Which provisions does a bill change, directly or indirectly? | `{"id", "bill": {"text"}, "law": [{"key", "label", "text"}]}` | `{"id", "key", "effect": "direct" or "indirect", "reason"}` |
| `collisions` | Do two provisions contradict each other? | `{"id", "a": {"key", "text"}, "b": {"key", "text"}}` | `{"id", "collide": true or false, "score": 0 to 1, "reason"}` |
| `internal-consistency` | Is an act inconsistent with itself? | `{"id", "act", "units": [{"key", "label", "text"}]}` | `{"id", "key", "start", "end", "rule", "reason"}` |

## Interface `glc-macro/1`

`python3 -I <entry>`, standard library only, one item per line on standard input, one result per line on standard output; no network; deterministic.

## How it is scored

On the frozen samples our own engines are scored on, with the held-out half kept unseen. The score is the area's headline measure (recall at the measured precision, or F1 for bill impact), computed by the same scorer. An entry is adopted only if it raises the held-out score without dropping below the area's precision floor. A sample is never used to tune and score the same entry. Your own `claimed_score` is reported beside ours.
