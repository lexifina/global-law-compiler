"""FLAG-60134 and FLAG-60135: numbered items carry their printed number as the label, and the
Armenian item stops U+2024 (one dot leader) and U+0589 (full stop) split items. Inputs copy the printed
form of held files (am-egov-gov-decrees-2024-01 41951.md; ru-naberezhnye-chelny postanovlenie 2019/2120.md)."""
from compiler.frontends.scripts import b1

TID, TH = "t:" + "1" * 64, "2" * 64


def build(gid, text, fname=None):
    A = text.encode("utf-8")
    m = b1.read_marks(gid, A, None, fname)
    out = {"tree": []}
    st = b1.nodes(out, TID, A, TH, m, dict(unit="n:xx", act="A", file=fname or "x.md", gid=gid), "w:a")
    rows = [(n["kind"], n.get("label_source"), n.get("label_raw"), (n.get("ext") or {}).get("label"),
             A[n["segments"][0][1]:n["segments"][0][2]].decode()) for n in out["node"][1:]]
    return st, rows


HY = ("\u0548\u0550\u0548\u0547\u0548\u0552\u0544\n\n"
      "1. \u054d\u0561\u0570\u0574\u0561\u0576\u0565\u056c \u0561\u0580\u0563\u0565\u056c\u0584\u0589\n\n"
      "2\u2024 \u054d\u0578\u0582\u0575\u0576 \u0578\u0580\u0578\u0577\u0574\u0561\u0576\u0589\n\n"
      "3\u2024 \u0546\u0561\u056d\u0561\u0580\u0561\u0580\u056b\u0576\u0589\n\n"
      "4. \u054e\u0565\u0580\u0561\u0570\u057d\u056f\u0578\u0572\u0578\u0582\u0569\u0575\u0578\u0582\u0576\u0568\u0589\n\n"
      "5\u0589 \u0548\u0582\u056a\u056b \u0574\u0565\u057b\u0589\n\n"
      "                    04.01.2024\n")


def test_hy_one_dot_leader_splits_items():
    st, rows = build("hy-Armn/1", HY)
    paras = [r for r in rows if r[0] == "paragraph"]
    assert [r[2] for r in paras] == ["1.", "2\u2024", "3\u2024", "4.", "5\u0589"]
    assert [r[3] for r in paras] == ["1", "2", "3", "4", "5"]
    assert all(r[1] == "text" for r in paras)
    assert all(r[4].startswith(r[2]) for r in paras)
    assert st["provisions"] == 0


def test_date_line_is_not_an_item():
    st, rows = build("hy-Armn/1", HY)
    assert not any(r[4].lstrip().startswith("04.01.2024") for r in rows)


def test_ru_multilevel_items_are_labelled():
    t = ("\u041f\u041e\u0421\u0422\u0410\u041d\u041e\u0412\u041b\u0415\u041d\u0418\u0415\n"
         "1.1. \u041f\u0435\u0440\u0432\u044b\u0439.\n"
         "1.3.1. \u0412\u0442\u043e\u0440\u043e\u0439 (\u043e\u0442\n03.08.2004);\n"
         "5.10 \u0422\u0440\u0435\u0442\u0438\u0439.\n"
         "1) \u043f\u043e\u0434\u043f\u0443\u043d\u043a\u0442;\n")
    st, rows = build("ru-Cyrl/1", t)
    paras = [r for r in rows if r[0] == "paragraph"]
    assert [r[2] for r in paras] == ["1.1.", "1.3.1.", "5.10"]
    assert [r[3] for r in paras] == ["1.1", "1.3.1", "5.10"]
    # the date continuation line and the "1)" sub-item stay in the item before
    assert "03.08.2004);" in paras[1][4] and "1)" in paras[2][4]


def test_label_raw_is_in_node_bytes():
    st, rows = build("ru-Cyrl/1", "\u0422\u0435\u043a\u0441\u0442\n1. \u0410.\n2. \u0411.\n10.\u0412.\n")
    paras = [r for r in rows if r[0] == "paragraph"]
    assert [r[2] for r in paras] == ["1.", "2.", "10."]
    assert all(r[4].startswith(r[2]) for r in paras)


def test_one_item_only_stays_whole_file():
    st, rows = build("ru-Cyrl/1", "\u0422\u0435\u043a\u0441\u0442\n1. \u0410.\n")
    assert st["provisions"] == 1 and [r[0] for r in rows] == ["provision"]


def test_other_script_item_stops():
    # zh: fullwidth digits and full stop U+FF0E (tw-tainan FL061026.md); my: U+104B (mm-kayin law-1.md);
    # bn: danda U+0964 (bd-rajshahi raj-bye-laws.md). Labels are normalised to ASCII digits.
    for gid, text, raws in [
        ("zh-Hant/1", "\u6a19\u984c\n\u3000\uff11\uff0e\u7532\u3002\n\u3000\uff12\uff0e\u4e59\u3002\n",
         ["\uff11\uff0e", "\uff12\uff0e"]),
        ("my-Mymr/1", "\u1000\u1001\n\u1041\u104b \u1000\u104b\n\u1042\u104b \u1001\u104b\n", ["\u1041\u104b", "\u1042\u104b"]),
        ("bn-Beng/1", "\u0995\u0996\n\u09e7\u0964\u0995\u0964\n\u09e8\u0964\u0996\u0964\n", ["\u09e7\u0964", "\u09e8\u0964"]),
    ]:
        st, rows = build(gid, text)
        paras = [r for r in rows if r[0] == "paragraph"]
        assert [r[2] for r in paras] == raws, gid
        assert [r[3] for r in paras] == ["1", "2"], gid
        assert all(r[1] == "text" for r in paras), gid


def test_year_first_dates_are_not_items():
    # ROC and ISO dates open lines in zh/ko/ja texts: "110.01.05", "2024.1.5"
    for t in ["110.01.05 \u516c\u544a", "2024.1.5 \u516c\u544a", "\uff11\uff11\uff10\uff0e\uff10\uff11\uff0e\uff10\uff15 \u516c\u544a"]:
        assert b1._item_label(t) is None, t
    assert b1._item_label("1.1.1 \u7532") == "1.1.1"
