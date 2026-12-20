# Copied unchanged from branch glc-p1-uk (99cafca7), compiler/frontends/common/verdicts.py,
# sha256 0d516623f5f569c23577fb045b63b4bb18620f9993d71c9a9e603fb206891924.
# Derived from the parsing literature lane (glc-tlpar) sandbox, compiler/frontends/common/verdicts.py,
# sha256 ed6646fc74ffcf33c3f00c908075d82134a23e22a3bee4eee9a336d8d0505bdf. Changed here: classify takes the
# expected applicable count per check (a denominator must equal it, not merely be positive); combine and
# shard_outcome added (review notes of 15 Dec 21:00-21:11 UTC).
"""Per-tree replay and validator evidence, and per-shard outcome. Nothing here infers a pass from a
bundle total or from an author metric: every positive verdict needs one row per applicable check whose
denominator equals the count the caller states for that tree."""
from collections.abc import Iterable, Mapping
from typing import Literal

Verdict = Literal['fail', 'unknown', 'not_applicable', 'pass']


def classify(results: Iterable[Mapping[str, object]], required: Iterable[str],
             applicability: Mapping[str, bool], expected: Mapping[str, int]) -> Verdict:
    """One tree. results: rows {check, ok, den}; required: check names; applicability: an explicit
    True/False per name (missing is not an exemption); expected: the applicable denominator per name
    (for example the number of as-received texts for a text replay).

    Any negative row for a required name gives 'fail', wherever it comes and whatever else is present.
    Otherwise 'pass' needs, for every applicable name, exactly one row with ok True and den an int equal
    to expected[name] > 0. Duplicates, missing rows, short or wrong-typed denominators give 'unknown'."""
    names = list(required)
    groups = {key: [] for key in names}
    for row in results:
        name = row.get('check')
        if isinstance(name, str) and name in groups:
            groups[name].append(row)
    if any(r.get('ok') is False for rows in groups.values() for r in rows):
        return 'fail'
    if not groups:
        return 'unknown'
    covered = False
    for key, rows in groups.items():
        applies = applicability.get(key)
        if applies is False:
            if rows:
                return 'unknown'  # a result for a check declared out of scope: the scope is in doubt
            continue
        if applies is not True or len(rows) != 1:
            return 'unknown'
        want = expected.get(key)
        if type(want) is not int or want <= 0:
            return 'unknown'
        row = rows[0]
        den = row.get('den')
        if row.get('ok') is not True or type(den) is not int or den != want:
            return 'unknown'
        covered = True
    return 'pass' if covered else 'not_applicable'


def combine(*verdicts: Verdict) -> Verdict:
    """Replay and validator verdicts of one tree: any fail fails; pass needs at least one pass and no
    unknown; all not_applicable stays not_applicable; no verdicts at all is unknown."""
    if not verdicts:
        return 'unknown'
    if 'fail' in verdicts:
        return 'fail'
    if 'unknown' in verdicts or any(v not in ('pass', 'not_applicable') for v in verdicts):
        return 'unknown'
    return 'pass' if 'pass' in verdicts else 'not_applicable'


STATUSES = ('emitted', 'held', 'error')


def shard_outcome(listed: Iterable[str], attempts: Iterable[Mapping[str, object]], exit_code: object) -> dict:
    """One shard. listed: the input ids of the shard list; attempts: one row per input {id, status in
    emitted/held/error, complete: bool for emitted trees}; exit_code: the process exit status.
    Counts are kept apart (attempted, emitted, complete trees, held, errors); the shard is publishable only
    when the process exited 0, every listed id has exactly one attempt and no other id appears, every
    status is known, every emitted tree is complete and there is no error."""
    want = list(listed)
    rows = list(attempts)
    ids = [r.get('id') for r in rows]
    out = {'listed': len(want), 'attempted': len(rows), 'exit_code': exit_code,
           **{s: sum(1 for r in rows if r.get('status') == s) for s in STATUSES},
           'complete_trees': sum(1 for r in rows if r.get('status') == 'emitted' and r.get('complete') is True)}
    reasons = []
    if type(exit_code) is not int or exit_code != 0:
        reasons.append('exit')
    if len(set(want)) != len(want) or len(set(ids)) != len(ids):
        reasons.append('duplicate id')
    if set(ids) != set(want):
        reasons.append('ids differ from the shard list')
    if any(r.get('status') not in STATUSES for r in rows):
        reasons.append('unknown status')
    if out['complete_trees'] != out['emitted']:
        reasons.append('incomplete tree')
    if out['error']:
        reasons.append('error')
    out['publish'] = not reasons
    out['reasons'] = reasons
    return out
