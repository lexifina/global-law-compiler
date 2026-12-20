# 2026-12-17 UTC | coverage-v1

Additive, immutable supplement for this timing group, not a replacement manifest.
From the group directory run `bash coverage-v1/check.sh` for both original and
supplement checks. `timing.py` reuses the gate-sweep1 pinned read-only reduction
(official score.legacy + score.route, no merit inputs) with a strict timing profile
instead of kit assumptions. The official functions need intact partitions;
only this group's ID projection is compared and retained. Score rows are
[ID,source,task,method,n,measured,Q,canonical manifest row SHA-256]. No approval.

`challenges.py` varies a parameter and predicts clean, faulty, stable, erased and
boundary outcomes for each ID, with deterministic shuffle. Case tuple:
[label,parameter,prediction,plain observation]. These are constructed controls for
the workload predicate, not readings, not raw reruns and not blinded reviewers.
Null in cases is erasure (duplicate: omit final value; gap: empty domain;
population: zero slots, zero demand). Cycle controls use symbolic none and erase.
`summary.py` cross-checks IDs and row hashes and produces ITEMS.md.
