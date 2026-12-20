from compiler.frontends.repoact import adapter as a


def test_header_and_date():
    source = ("## AN ACT\nFor relief.\nJune 3, 1948\n[H. R. 123]\n[Private Law 4]\n\n"
              "That the authority may pay.\nApproved June 3, 1948.\n")
    chunks = a.layout(source, None)[4]
    assert [(a._kind(c["path"]), c["a"]) for c in chunks] == [
        ("preamble", 0), ("provision", 6), ("furniture", 7)]


def test_history_and_effective():
    source = "# 407.516.\n\n1. Rule.\n\n\xad\xad--------\n(L. 1983 S.B. 9)\nEffective 1-01-17\n"
    chunks = a.layout(source, None)[4]
    assert [(a._kind(c["path"]), c["a"]) for c in chunks] == [
        ("provision", 2), ("note", 4), ("note", 6)]
    assert len(a.layout(source.replace("(L.", "(See"), None)[4]) == 1
