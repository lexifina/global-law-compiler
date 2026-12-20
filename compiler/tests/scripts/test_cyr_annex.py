"""Cyrillic-script annex headings ("Приложение № 2", "Додаток 11", "ПРИЛОЖЕНИЕ") open an annex node
instead of running on inside the last item or article (absorb census at 0c5fd568: ru 2,393 and ua
1,291 annex hits). Inputs copy the printed form of held municipal acts (ru-inzhavinsky-district,
ru-kommunar, ua local units)."""
from compiler.frontends.scripts import b1

TID, TH = "t:" + "1" * 64, "2" * 64


def build(gid, text):
    A = text.encode("utf-8")
    m = b1.read_marks(gid, A, None, "x.md")
    out = {"tree": []}
    st = b1.nodes(out, TID, A, TH, m, dict(unit="n:xx", act="A", file="x.md", gid=gid), "w:a")
    rows = [(n["kind"], n.get("label_raw"), (n.get("ext") or {}).get("label"),
             A[n["segments"][0][1]:n["segments"][0][2]].decode()) for n in out["node"][1:]]
    return st, rows, A, out["node"]


RU_ITEMS = ("ПОСТАНОВЛЕНИЕ\n\n1. Утвердить административный регламент.\n\n"
            "2. Контроль за исполнением возложить на заместителя главы, согласно приложению 1.\n\n"
            "Глава района И.И. Иванов\n\n"
            "                                   Приложение № 2\n"
            "к Административному регламенту\n\nФорма заявления\n\n"
            "ПРИЛОЖЕНИЕ\nУТВЕРЖДЁН\n\nСостав комиссии\n")


def test_ru_annex_cuts_items():
    st, rows, A, _ = build("ru-Cyrl/1", RU_ITEMS)
    paras = [r for r in rows if r[0] == "paragraph"]
    assert [r[2] for r in paras] == ["1", "2"]
    assert not any("Приложение" in r[3] for r in paras)
    ann = [r for r in rows if r[0] == "annex"]
    assert [(r[1], r[2]) for r in ann] == [("Приложение № 2", "2"), ("ПРИЛОЖЕНИЕ", "")]
    assert ann[0][3].lstrip().startswith("Приложение № 2") and "Форма заявления" in ann[0][3]
    assert "Состав комиссии" in ann[1][3]
    assert st["provisions"] == 0


RU_ARTS = ("Статья 1. Общие положения\n\nТекст статьи.\n\nСтатья 2. Срок\n\nТекст.\n\n"
           "Приложение 1 к Положению\n\nТаблица\n")


def test_ru_annex_after_articles():
    st, rows, _, _ = build("ru-Cyrl/1", RU_ARTS)
    provs = [r for r in rows if r[0] == "provision"]
    assert len(provs) == 2 and "Приложение" not in provs[1][3]
    assert [(r[1], r[2]) for r in rows if r[0] == "annex"] == [("Приложение 1", "1")]
    assert st["provisions"] == 2


UA = ("РІШЕННЯ\n\n1. Затвердити Порядок.\n\n2. Контроль покласти на комісію.\n\n"
      "Додаток 11\nдо Порядку\n\nЗАТВЕРДЖЕНО\n\nФорма\n")


def test_ua_dodatok():
    _, rows, _, _ = build("uk-Cyrl/1", UA)
    assert [r[2] for r in rows if r[0] == "paragraph"] == ["1", "2"]
    assert [(r[1], r[2]) for r in rows if r[0] == "annex"] == [("Додаток 11", "11")]


def test_annex_word_in_sentence_or_list_is_not_a_heading():
    t = ("1. Утвердить порядок.\n\n2. Перечень, согласно приложению 1.\n\n"
         "Приложение:\n- список на 3 л.\n\nприложение 2 к решению\n"
         "Приложение № 3 к настоящему постановлению утверждено решением.\n")
    _, rows, _, _ = build("ru-Cyrl/1", t)
    assert not any(r[0] == "annex" for r in rows)


def test_no_text_lost_and_none_twice():
    for gid, t in (("ru-Cyrl/1", RU_ITEMS), ("ru-Cyrl/1", RU_ARTS), ("uk-Cyrl/1", UA)):
        _, _, A, nodes = build(gid, t)
        cov = [0] * len(A)
        for n in nodes[1:]:
            if n["parent_key"] != nodes[0]["node_key"]:
                continue
            for _, s0, e0, _ in n["segments"]:
                for i in range(s0, e0):
                    cov[i] += 1
        assert max(cov) == 1
        assert all(c == 1 or A[i:i + 1].isspace() for i, c in enumerate(cov))
