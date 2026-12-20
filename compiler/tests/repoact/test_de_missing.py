from compiler.frontends.repoact import adapter as a


def test_municipal_notice():
    prefix = "# Register\n\n- Gemeinde: X\n- Datum: 2018\n\n- Text: "
    for body, kinds in [("nicht übernommen - siehe Quelle", ["note", "unparsed"]),
                        ("Die Satzung gilt.", ["provision"])]:
        chunks = a.layout(prefix + body + "\n", None)[4]
        assert [a._kind(c["path"]) for c in chunks] == kinds
        if len(chunks) == 2:
            assert chunks[0]["b"] == chunks[1]["a"] == 5
