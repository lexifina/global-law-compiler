# What happens after you submit

![Contributions pass through one intake, then the same checks as our own work: errors through blind reading, adjudication and the official check; detectors through a sandbox run and a blind random test; formal entries through a sandbox compile and review; linting and macro entries through frozen-sample scoring](pipeline.svg)

Solid boxes run automatically now. Dashed boxes are done by hand for now, or are built but switched off.

## 1. Intake, every 30 minutes

1. **Read.** New or changed issues and pull requests labelled `contribution`, and new folders under `contributions/submissions/` on `main`.
2. **Validate** against the [schema](../../contributions/schema) of its type. If it fails, the reply lists each problem.
3. **Find the act.**
   - **Held:** the words are matched byte for byte in our copy, giving the provision key (the stable id of the unit), the quote's place and hash, and links to our copy and the official page.
   - **Not held:** an official-source lookup is queued. We fetch only from the official publisher, at most one request a second per host, obeying robots.txt, never behind a login. The report waits until the act is added.
4. **Look for duplicates.** The same provision key and words link to the existing record; nothing is counted twice.
5. **Route** to its lane, draft a reply and record the status.

## 2. Errors

The same queue as our own findings. Two independent readers see the words and the question, never your claim, your name or each other's answer. If they differ, fresh readers adjudicate. The official page is checked. A confirmed error is counted once, under its provision key, and withdrawn if later disproved ([how we decide](../guides/error-pipeline.md)).

## 3. Detection methods

1. **Sandbox run.** A throwaway account with no network, no credentials and no access to our data beyond the sample, with CPU, memory and time limits. Contributed code never runs with our keys and never reaches the internet.
2. **Seeded sample** of held provisions, drawn with a seed derived from the submission, so the draw can be repeated. Every flag is checked: its key exists and its quote equals the text at its offsets.
3. **Blind random test,** as for our own kinds: random flags read blind against the official text. A kind is certified per country when 300 random flags have at most 1 wrong; its flags then count in bulk while certification holds. Otherwise its flags join the reading queue one by one.

## 4. Formal library

1. **Sandbox compile.** No `sorry`, `admit`, trusted evaluation or new axioms; every `check-sat` answers as expected.
2. **Review.** Does the statement say what is claimed, without being true by construction, and is it reusable across countries?
3. **Library index,** with credit. A claimed defect in a specific law also goes to blind adjudication.

## 5. Linting and macro

Scored on the frozen held-out samples our own engines are scored on, with the same scorer. Adopted only if it raises the held-out score and keeps the precision floor; the score is published with the release.

## Acceptance criteria

| Type | Accepted when |
|---|---|
| Error | Two matching blind decisions that it is an error, and the official text shows the words. |
| Detection method | It runs within the limits and its flags are valid. Its flags count only once read, or once its kind is certified. |
| Formal entry | It compiles under the [proof standard](../../formal/admission/STANDARD.md) checks above and passes review. |
| Linting or macro entry | It raises the held-out score at the precision floor. |

No check is loosened for contributions, and everything is counted once.

## Credit

Each accepted contribution is credited as you chose (a name, your GitHub handle, or anonymous) with the issue or pull request and the date: in the error's record, in the detector's release notes, in the library index entry, or in the engine release.

## Not yet automatic

- Replies are drafted automatically and posted by a maintainer.
- Readers take contributed errors from the intake queue by hand.
- The sandbox is built but switched off; a maintainer runs contributed code in it for now.
- Lookups of acts we do not hold are queued and run by hand.
- Frozen-sample scoring of linting and macro entries, and admission to the library index, are run by hand.
