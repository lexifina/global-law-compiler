"""Summarize outcome metadata only. Never supply command lines or source data."""
import re
from collections.abc import Iterable


def summarize(events: Iterable[tuple[str, int, int | None, int]]) -> dict[str, dict[str, int]]:
    """Consume (task_digest, sequence, producer_exit_or_None, elapsed_ms).

    Use a private keyed digest (64 lowercase hex) of a framed task identity
    including executable, arguments, input version and code pin. Keep keys and
    raw arguments outside the events. Sequence strictly increases per digest.
    Missing results interrupt a streak; recovered counts immediate transitions
    from observed failure to success, not the number of errors before success.
    A streak is over supplied attempts only; include missing events explicitly.
    """
    last = {}
    rows = {}
    for task, seq, rc, ms in events:
        if (type(task) is not str or not re.fullmatch('[0-9a-f]{64}', task)
                or type(seq) is not int or seq <= last.get(task, -1)
                or (rc is not None and type(rc) is not int)
                or type(ms) is not int or ms < 0):
            raise ValueError('invalid or unordered event')
        last[task] = seq
        row = rows.setdefault(task, dict(attempts=0, failed=0, unknown=0,
                                         trailing_failures=0, recovered=0, failed_ms=0))
        row['attempts'] += 1
        if rc is None or rc == 0:
            if rc is None:
                row['unknown'] += 1
            elif row['trailing_failures']:
                row['recovered'] += 1
            row['trailing_failures'] = 0
        else:
            row['failed'] += 1
            row['failed_ms'] += ms
            row['trailing_failures'] += 1
    return rows
