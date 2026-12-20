# Contributing errors, methods and libraries

You can send us four kinds of contribution. Each has a form on GitHub and a JSON format for pull requests.

| Type | What you send | Form | Schema | Example |
|---|---|---|---|---|
| A new error | One error: jurisdiction, act, provision, the exact words, what is wrong and why, the official source | [error](../../.github/ISSUE_TEMPLATE/error.yml) | [error.schema.json](../../contributions/schema/error.schema.json) | [example](../../contributions/examples/error/submission.json) |
| A detection method | A detector with a fixed interface; its own measured precision if you ran it | [detector](../../.github/ISSUE_TEMPLATE/detector.yml) | [detector.schema.json](../../contributions/schema/detector.schema.json) | [example](../../contributions/examples/detector) |
| A formal library entry | A Lean lemma or theory, or a Z3 encoding, reusable across countries | [formal](../../.github/ISSUE_TEMPLATE/formal.yml) | [formal.schema.json](../../contributions/schema/formal.schema.json) | [Lean](../../contributions/examples/formal-lean), [Z3](../../contributions/examples/formal-z3) |
| A linting or macro entry | A rule or engine for bill impact, collisions or internal inconsistency | [linting](../../.github/ISSUE_TEMPLATE/linting.yml) | [linting.schema.json](../../contributions/schema/linting.schema.json) | [example](../../contributions/examples/linting) |

Details: [errors](errors.md), [detection methods](detectors.md), [formal library](formal.md), [linting and macro](linting.md). What happens after you submit: [pipeline](pipeline.md).

## How to submit

- **One error, or one file of code:** open an issue with the matching form. Its title starts with the type, for example `[error]`.
- **Anything with several files:** open a pull request that adds one folder, `contributions/submissions/<type>/<your-handle>-<short-name>/`, holding `submission.json` and the files it lists. Change nothing else. The [pull request template](../../.github/pull_request_template.md) has the checklist.

Validate a `submission.json` before sending with any JSON Schema validator (draft 2020-12), against the schema of its type.

## What we accept

- **Nothing is loosened for contributions.** A contributed error passes the same blind reading, official check and counting rule as our own. A detector passes the same random test as our own kinds. A proof meets the same [proof standard](../../formal/admission/STANDARD.md).
- **Every error counts once.** An error we already hold keeps its record; your report is linked to it, and credited if it adds evidence.
- **Credit.** The record of each accepted error, detector, library entry or engine release names the contributor as you choose (a name, your GitHub handle, or anonymous), with the issue or pull request and the date.
- **Acts we do not hold.** Name the act and give its official link. We find it on the official publisher's site and add it, under our collection rules. If we hold it, we link your report to our copy by its provision key.
- **Licence.** Contributions are dedicated to the public domain (CC0 1.0), like this repository.
- **No personal data** about anyone, no credentials, and no law text beyond the words at issue.

Report a security problem privately ([SECURITY.md](../../SECURITY.md)), never in an issue.
