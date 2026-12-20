import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Off-server runs (a fresh clone): some tests need the private lint engine (lawlint, compiler/frontends/LINT_ENGINE_PIN)
# or data that only the lint server holds (/data/lint/..., listed in tools/test_data_paths.txt). When that engine or
# data is really absent, such a test is reported as skipped with the reason, instead of failing or erroring. Where the
# engine and the data are present (the lint server), nothing changes: every failure stays a failure.
import pytest

_FE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "frontends")
_SERVER_ROOT = os.environ.get("GLC_SERVER_DATA_ROOT", "/data/lint")
_DATA_PATH = re.compile(re.escape(_SERVER_ROOT.rstrip("/")) + r"/[^\s'\"\]\),:;]+")
_ENGINE_MISSING = ("No module named 'lawlint'", "lint engine not available")
_engine = None


def engine_available():
    """True when the front ends can import lawlint: GLC_LINT_ENGINE or the pinned export has a lawlint folder."""
    global _engine
    if _engine is None:
        try:
            if _FE not in sys.path:
                sys.path.append(_FE)
            import lint_engine
            d = lint_engine.engine_dir()
            _engine = os.path.isdir(os.path.join(d, "lawlint"))
        except Exception:
            _engine = False
    return _engine


def _missing_reason(text):
    if any(m in text for m in _ENGINE_MISSING) and not engine_available():
        return "needs the lint engine (lawlint), which is not in this repository: see compiler/frontends/lint_engine.py"
    if os.path.isdir(_SERVER_ROOT) and not os.environ.get("GLC_SKIP_MISSING_DATA"):
        return None   # on the server a missing path is a real failure
    for p in _DATA_PATH.findall(text):
        if not os.path.exists(p):
            return "needs lint-server data %s (tools/test_data_paths.txt), not present here" % p
    return None


def _text(excinfo):
    parts, e, seen = [], excinfo.value, set()
    while e is not None and id(e) not in seen:
        seen.add(id(e))
        parts.append("%s: %s" % (type(e).__name__, e))
        for a in ("stderr", "output", "filename"):
            v = getattr(e, a, None)
            if isinstance(v, bytes):
                v = v.decode("utf-8", "replace")
            if v:
                parts.append(str(v))
        if isinstance(e, ModuleNotFoundError) and e.name:
            parts.append("No module named '%s'" % e.name)
        e = e.__cause__ or e.__context__
    return "\n".join(parts)


def _to_skip(report, excinfo, where):
    if excinfo is None or report.outcome != "failed":
        return
    reason = _missing_reason(_text(excinfo) + "\n" + str(report.longrepr))
    if reason:
        report.outcome = "skipped"
        report.longrepr = (str(where[0]), where[1], "Skipped: " + reason)
        if hasattr(report, "wasxfail"):
            del report.wasxfail


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if call.excinfo is not None and not hasattr(rep, "wasxfail"):
        _to_skip(rep, call.excinfo, item.location[:2])


@pytest.hookimpl(hookwrapper=True)
def pytest_make_collect_report(collector):
    outcome = yield
    rep = outcome.get_result()
    if rep.outcome == "failed":
        class _E:   # the collection error, as text
            value = Exception(str(rep.longrepr))
        _to_skip(rep, _E, (getattr(collector, "path", collector.nodeid), 0))
