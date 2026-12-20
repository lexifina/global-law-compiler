# contributions/

Formats and folders for contributions from outside the team ([docs/contributing](../docs/contributing/README.md)).

```
schema/        one JSON Schema per type: error, detector, formal, linting
examples/      one filled example per type, with its files
submissions/   contributions sent by pull request: submissions/<type>/<handle>-<short-name>/submission.json and its files
```

Contributed code is untrusted: it is never imported or run here, only in the intake's sandbox.
