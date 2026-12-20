"""Recall fixtures for common.contents_block: a printed contents list that repeats the body's
labels must not add provisions; the body count equals the number of body provisions."""
import re

from compiler.frontends.common.contents_block import HEAD_RE, drop_inside, find_contents, toc_norm

SEC = re.compile(r"^\s*(\d+[A-Z]?)\.\s")


def key(line):
    m = SEC.match(line)
    return m.group(1) if m else None


EN = """FINANCE ACT
ARRANGEMENT OF SECTIONS
PART I PRELIMINARY
1. Short title ........ 2
2. Interpretation ..... 2
PART II TAX
3. Charge ............. 3

BE IT ENACTED by Parliament as follows:
PART I PRELIMINARY
1. Short title. This Act may be cited as the Finance Act.
2. Interpretation. In this Act, unless the context otherwise requires,
PART II TAX
3. Charge. Tax is charged on income.
""".splitlines()


def chunks_of(lines):
    starts = [i for i, ln in enumerate(lines) if key(ln)]
    return [dict(path=[key(lines[a])], a=a, b=b) for a, b in zip(starts, starts[1:] + [len(lines)])]


def test_restart_counts_body_only():
    run = find_contents(EN, key)
    assert run is not None and run.how == "restart"
    assert EN[run.head] == "ARRANGEMENT OF SECTIONS"
    body = [c for c in chunks_of(EN) if c["a"] >= run.body_start]
    assert len(body) == 3
    out = drop_inside(chunks_of(EN), run.head, run.body_start, [dict(path=["furn:contents"], a=run.head, b=run.body_start)])
    assert [c["path"][0] for c in out] == ["furn:contents", "1", "2", "3"]
    covered = sorted(i for c in out for i in range(c["a"], c["b"]))
    assert len(covered) == len(set(covered))          # no line in two nodes


def test_body_heading_above_restart_stays_with_body():
    run = find_contents(EN, key)
    assert EN[run.body_start] == "PART I PRELIMINARY"      # repeats a contents line: body side
    run2 = find_contents(EN, key, enacting_re=re.compile(r"^BE IT ENACTED"))
    assert EN[run2.body_start].startswith("BE IT ENACTED")


def test_enacting_fallback_when_no_restart():
    lines = ["CONTENTS", "1. Citation", "2. Commencement", "The Minister, in exercise of the powers, makes:",
             "Citation. These Regulations may be cited as ..."]
    assert find_contents(lines, key) is None
    run = find_contents(lines, key, enacting_re=re.compile(r"in exercise of the powers"))
    assert run.how == "enacting" and run.body_start == 3


def test_no_heading_no_run():
    assert find_contents(EN[2:], key) is None


def test_heading_must_stand_alone():
    assert not HEAD_RE.match("Contents of the register shall include")
    for h in ("CONTENTS", "Table of Contents", "INHALTSÜBERSICHT", "目次", "目 次", "Sisukord", "SPIS TREŚCI", "Obsah"):
        assert HEAD_RE.match(h), h


def test_toc_norm_strips_leaders():
    assert toc_norm("1. Short title ........ 2") == "1. short title"
    assert toc_norm("Charge … … … 12") == "charge"
    assert toc_norm("Charge………12") == "charge"


def test_reference_lines_need_key_none():
    lines = ["目次", "第一条 目的", "第二条 定義", "本則", "第一条 この法律は、", "第二条 この法律において、第一条第一項に"]
    jk = lambda ln: (re.match(r"^第([一二三四五六七八九十]+)条(?!第)", ln) or [None, None])[1]
    run = find_contents(lines, jk)
    assert run.body_start == 4 and run.first == 1
