"""The scheduler gives each worker its log file and keeps no open handle of its own."""
import sys


def test_log_files_are_closed_in_the_parent(tmp_path, monkeypatch):
    from compiler.frontends.courts import schedule
    logs = []

    class Done:
        returncode = 0

        def __init__(self, cmd, stdout=None, stderr=None):
            assert not stdout.closed
            logs.append(stdout)

        def poll(self):
            return 0

    monkeypatch.setattr(schedule.inventory, "table", lambda c: (None, [{}] * (schedule.bulk.SIZE + 1)))
    monkeypatch.setattr(schedule.subprocess, "Popen", Done)
    monkeypatch.setattr(schedule.time, "sleep", lambda s: None)
    monkeypatch.setattr(schedule.os, "getloadavg", lambda: (0.0, 0.0, 0.0))
    monkeypatch.setattr(sys, "argv", ["schedule", "--courts", "x-a", "--chunk", "1", "--log", str(tmp_path), "--workers", "1"])
    schedule.main()
    assert len(logs) == 2 and all(f.closed for f in logs)
