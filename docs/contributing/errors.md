# A new error

One error in the law as published. Schema: [error.schema.json](../../contributions/schema/error.schema.json). Example: [submission.json](../../contributions/examples/error/submission.json).

## Required

| Field | Meaning |
|---|---|
| `jurisdiction` | Country, region or body: ISO code or English name. |
| `act.title` | The act's title as published. Add `act.number`, `act.date` and `act.official_url` when you have them, and `act.held_id` if you know our id for it. |
| `provision` | Article, section or paragraph, as printed. |
| `quote` | The exact words, copied from the official text. We match them byte for byte against our copy. |
| `what_is_wrong` | One or two sentences. |
| `why` | Why it is an error: what you checked, such as other language versions, earlier and later versions, amendments, or the rules that might resolve it. |
| `source_url` | The official publisher's page or scan showing these words. |

## Optional

`level`, `language`, `text_date` (the version you read), `other_text` (for a clash: the other provision, quoted, with its official link), `proposed_kind`, `proposed_labels` (values listed in the [schema](../../contributions/schema/error.schema.json)), and `evidence` (links with notes).

## What counts as an error

A fault in the law as written that no ordinary rule of interpretation resolves: a doubled or missing word, a reference to a provision that does not exist or no longer applies, numbers that disagree, a list with two items of the same number, two rules that cannot both be followed. A difference between our copy and the official text is a fault in our copy, not in the law: report it too, it is fixed separately. Clashes with higher law stay leads until decided ([how we decide](../guides/error-pipeline.md)).
