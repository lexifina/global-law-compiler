"""FLAG-10221: a very long digit run in a designation is not a number (None), never an error.
Conversion is bounded before int(); no interpreter limit is changed."""
import sys

import pytest

from compiler.frontends.scripts import hook, labels as L, numerals as N

RUN = "1" * 4301
GIDS = sorted(L.GRAMMARS)
LINES = [("ja-Jpan/1", "\u7b2c" + RUN + "\u6761"), ("zh-Hans/1", "\u7b2c" + RUN + "\u6761"),
         ("zh-Hant/1", "\u7b2c" + RUN + "\u689d"), ("ko-Kore/1", "\uc81c" + RUN + "\uc870"),
         ("hy-Armn/1", "\u0540\u0578\u0564\u057e\u0561\u056e " + RUN), ("ru-Cyrl/1", "\u0421\u0442\u0430\u0442\u044c\u044f " + RUN),
         ("ja-Jpan/1", "\u7b2c" + "\u4e00" * 4301 + "\u6761"), ("ar-Arab/1", "\u0627\u0644\u0645\u0627\u062f\u0629 " + "\u0661" * 4301)]


def test_no_interpreter_limit_changed():
    import os
    d = os.path.dirname(N.__file__)
    for f in os.listdir(d):
        if f.endswith(".py"):
            assert "set_int_max_str_digits" not in open(os.path.join(d, f), encoding="utf-8").read(), f


@pytest.mark.parametrize("gid,line", LINES)
def test_long_run_fails_closed(gid, line):
    lab = hook.designation(gid, line)
    assert lab is None or len(lab.label) <= N.MAX_DIGITS + 8


@pytest.mark.parametrize("gid", GIDS)
def test_every_grammar_long_run(gid):
    for s in (RUN, "\u0967" * 4301, "\u0e51" * 4301, "\uff11" * 4301):
        hook.designation(gid, s)                       # no exception
        hook.designation(gid, "# " + s + ".")


def test_bn_lead_long_run_and_control():
    assert hook.lead_designation("bn-Beng/1", "\u09ea" * 4301 + "\u09f7 \u0995") is None
    lab = hook.lead_designation("bn-Beng/1", "\u09ea\u09f7 \u0995")
    assert lab is not None and lab.label == "4"


def test_numerals_bound():
    assert N.number("1" * N.MAX_DIGITS) == int("1" * N.MAX_DIGITS)
    assert N.number("1" * (N.MAX_DIGITS + 1)) is None
    assert N.number("\u4e00" * (N.MAX_DIGITS + 1)) is None
    assert N.number("\u516b\u767e\u5341\u4e03") == 817
    assert L.num("1" * 4301) is None


def test_sort_key_long_runs():
    assert L.sort_key("1" * 5000) > L.sort_key("9" * 4999)
    assert L.sort_key("010") == L.sort_key("10") and L.sort_key("10") > L.sort_key("9")
