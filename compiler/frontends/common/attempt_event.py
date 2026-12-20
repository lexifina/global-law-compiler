"""Private identity for producer attempts. No persistence or command execution."""
import hmac

from .attempt_probe import summarize


def task_digest(key: bytes, argv: tuple[bytes, ...], input_version: bytes, pin: bytes) -> str:
    """Frame and authenticate the task. Include relevant environment in input_version.

    Use a private random key shared only within one measurement scope. Never log
    the arguments or key. Include the exact input snapshot, working context and
    executable identity. Do not infer equivalence across changed pins or keys.
    """
    if (type(key) is not bytes or len(key) < 32 or type(argv) is not tuple
            or not argv or not argv[0] or not input_version or not pin):
        raise ValueError('incomplete identity')
    mac = hmac.new(key, b'producer-task-v1\0', 'sha256')
    for value in (input_version, pin, *argv):
        if type(value) is not bytes:
            raise ValueError('expected byte fields')
        mac.update(len(value).to_bytes(8, 'big'))
        mac.update(value)
    return mac.hexdigest()


def outcome(task: str, sequence: int, producer_exit: int | None,
            start_ns: int, end_ns: int) -> tuple[str, int, int | None, int]:
    """Return an attempt_probe event. Use monotonic timestamps and None for unknown exit.

    Use one ordered sequence per task. A transport failure is not the remote
    producer's exit. Emit an unknown outcome if that exit was not observed.
    """
    if type(start_ns) is not int or type(end_ns) is not int or not 0 <= start_ns <= end_ns:
        raise ValueError('invalid monotonic interval')
    event = (task, sequence, producer_exit, (end_ns - start_ns) // 1_000_000)
    summarize([event])
    return event
