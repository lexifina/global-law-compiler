from compiler.frontends.repoact import adapter


def test_signed_office_pair():
    body = "26. § A.\n\n27. § B.\n"
    for tail in [" X. Y. s. k.,\n miniszterelnök\n", "X. Y. s. k.,\n\nminiszterelnök\n"]:
        cs = adapter.layout(body + tail, None)[4]
        assert cs[-2]["b"] == cs[-1]["a"] == 3
        assert adapter._kind(cs[-1]["path"]) == "furniture"
    for tail in ["miniszterelnök\n", "X. Y. s. k.,\nminiszterelnök\nB."]:
        assert len(adapter.layout(body + tail, None)[4]) == 2


def test_office_before_new_material():
    for title, kind in [("III. rész HATÁROZATOK", "unparsed"),
                        ("1. melléklet a 426/2016. (XII. 15.) Korm. rendelethez", "annex")]:
        body = "26. § A.\n\n27. § B.\nX. Y. s. k.,\nminiszterelnök\n"
        cs = adapter.layout(body + title + "\nMore.\n", None)[4]
        assert [(adapter._kind(c["path"]), c["a"]) for c in cs[-2:]] == [("furniture", 3), (kind, 5)]
