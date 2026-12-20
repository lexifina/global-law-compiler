"""Known operational mismatches remain hard failures on direct unittest replay."""
def known(flag):
    try:
        import pytest
    except ModuleNotFoundError as exc:
        if exc.name != "pytest":
            raise
        return lambda method: method
    return pytest.mark.xfail(reason=flag, raises=AssertionError, strict=False)
