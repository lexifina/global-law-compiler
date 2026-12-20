# A detection method

A detector reads units of held law text and raises flags. Schema: [detector.schema.json](../../contributions/schema/detector.schema.json). Example: [doubled_word.py](../../contributions/examples/detector/doubled_word.py).

## Interface `glc-detector/1`

- **Run:** `python3 -I <entry>`, Python 3.12, standard library only.
- **Input,** on standard input: one unit per line, `{"key", "cc", "lang", "act", "prov", "text"}`. `key` is an opaque unit id; `text` is the provision's held text.
- **Output,** on standard output: one flag per line, `{"key", "start", "end", "quote", "kind", "reason"}`. `start` and `end` are character offsets into `text`, and `quote` must equal `text[start:end]`.
- **Limits:** no network, no files outside its own folder, deterministic, at most 2 GB of memory and 10 minutes per 10,000 units.

## What to send

`entry`, `files`, `description`, `kind` (ideally one of the kinds in the [error schema](../../contributions/schema/error.schema.json)), `question` (the yes or no question a reader answers for each flag, without your detector's reason), and `languages` (`*` for any). Optional: `jurisdictions`.

**Preferred, not required:** `self_test`, your own run over part of the corpus (from our source repositories): which part and at which commit, units scanned, flags raised, how many flags you drew at random and checked against the official text, and how many were real.

## How it is measured

We run it in a sandbox over a seeded sample of the law we hold, then draw flags at random and have them read blind, exactly as for our own kinds. A kind is certified for a country when 300 random flags have at most 1 wrong; until then its flags are read one by one. Your own figure is reported beside ours, never in place of it.
