from compiler.frontends.repoact import adapter as a


def test_approved_decree():
    head = "ПОСТАНОВЛЕНИЕ\nПравительство постановляет:1. Утвердить Правила.\n"
    tail = "Подпись УТВЕРЖДЕНЫ\nпостановлением Правительства\nРоссийской Федерации\nПравила.\n"
    for source, kinds in [(head + tail, ["provision", "unparsed"]),
                          (head + tail.replace("УТВЕРЖДЕНЫ", "Пример"), ["provision"])]:
        chunks = a.layout(source, None)[4]
        assert [a._kind(c["path"]) for c in chunks] == kinds
        if len(chunks) == 2:
            assert chunks[1]["a"] == 2
