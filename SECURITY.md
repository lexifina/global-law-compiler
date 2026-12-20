# Security

Report a vulnerability privately, never in an issue, pull request or commit message: everyone with access to the repository can read those.

- **How:** use GitHub's private vulnerability reporting: the repository's **Security** tab, then **Report a vulnerability**. The report opens a draft security advisory that only the maintainers and you can see; the fix is prepared there and published when it is ready.
- **What to include:** the affected file or command and revision, what an attacker can do, and the smallest steps that show it. Do not include personal data or law texts you are not allowed to share.

In scope: the code in this repository (the compiler in `compiler/`, `tools/`, the checks and ledger in `pipeline/`, the proof and solver sources in `formal/`), and any credential or personal data found in it. Problems in a law text belong to its source repository; report those as an error in that repository.
