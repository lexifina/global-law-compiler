<!-- For a contribution (an error, a detection method, a formal library entry, a linting or macro entry), keep this checklist. For other changes, delete it and describe the change. -->

## Contribution

- Type: error / detector / formal / linting
- Folder: `contributions/submissions/<type>/<handle>-<short-name>/`

## Checklist

- [ ] The folder holds `submission.json`, valid against `contributions/schema/<type>.schema.json`, and only the files it lists.
- [ ] Nothing outside that folder is changed.
- [ ] Code uses the standard library only and needs no network (detectors and linting); Lean has no `sorry`, `admit` or new axioms.
- [ ] Quotes are copied exactly from the official text, with the official link.
- [ ] If I ran a detector over part of the corpus, `self_test` says which part and how the random sample was checked.
- [ ] No personal data, credentials or law text beyond the words at issue.
- [ ] I dedicate this contribution to the public domain (CC0 1.0).
