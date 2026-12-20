# Reproduce what the global law compiler does

One page per capability. Every page has the same parts: **what it does**; **what you need** (data, versions, disk, time); **the commands** on a small public sample; **the expected output**; **how to scale it up**; **limits** (what it misses, what is not public, known false alarms and their guards); **where the code lives**. Every `bash` block, and each optional step a transcript names, was run on 17 December 2026 in a new, empty folder with fresh clones and a fresh venv (Ubuntu 24.04.5, Python 3.12.3, Git 2.43.0); the transcripts are in [verification/reproduce](../verification/reproduce). Steps a page marks as not tested or not run were not.

| # | Capability | Reproduces from public data | Needs more |
|---|---|---|---|
| 1 | [Collecting law as versioned history](reproduce/collect.md): one provision per file, one dated commit per change, provenance in each commit | Yes | |
| 2 | [Parsing into syntax trees and the identity of provisions](reproduce/trees.md): six Polish trees in minutes, three pilot builds byte for byte | The public laws and source pins, yes | The builds use pinned earlier revisions of the compiler, and that history is not public |
| 3 | [Linting laws](reproduce/lint.md): repeated words, punctuation, impossible dates, numbering, dead references, scale gaps | The standalone checks, yes | The mechanical engine runs on the lint server |
| 4 | [Identifying each type of error](reproduce/error-types.md): text slips, references, numbers and dates, numbering, inconsistencies within an act, collisions between acts, friction between levels, the boundary of international and national law, several versions, implementation | One worked public example per type | Some types are found only by readers, some not yet automated (said per type) |
| 5 | [Confirmation](reproduce/confirm.md): independent readers who never see the claim, the official page, validated checks, random re-checks, withdrawals | The protocol, with readers of your choice | The readings behind the count are not public |
| 6 | [The errors database](reproduce/database.md): building it and querying it | A small database with the same views | The real database is on the lint server |
| 7 | [Solver questions and machine-checked proofs](reproduce/proofs.md) | The proofs and solver files, yes | The pinned runs use earlier revisions of the compiler, and that history is not public |
| 8 | [Linting a bill](reproduce/bills.md): a Czech bill against the law it amends, with a control of planted slips | Yes, with this repository | Amendment instructions are read for Czechia only |
| 9 | [Coverage: how much of each country's law is held, by level](reproduce/coverage.md) | The combination and one country's own count | Per-country denominators are not public |

**Start here:** [collect](reproduce/collect.md) (one minute, no account), then [error types](reproduce/error-types.md) (one minute).

To run a page as tested: `python3 -I tools/guide_blocks.py docs/reproduce/<page>.md > page.sh`, then `GLC=/path/to/this/checkout bash page.sh` in an empty folder. Blocks fenced as `bash` are the tested commands, in order; `sh` blocks are alternatives, optional steps or templates; `text` blocks are expected output. Blocks that say "on the lint server" need a shell there.

**What a reproduction shows.** These pages reproduce methods and samples, not the headline count: the confirmed errors in the [error explorer](https://lexifina.com/global-law/errors) rest on many runs, readings and official pages recorded on the lint server. Every confirmed error carries its official link, which is the public check of that error. A flag is not an error until it is confirmed, and a clash with higher or international law stays a lead until a court or parliament decides.
