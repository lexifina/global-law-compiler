"""FX9 (18 Dec 2026): Maghreb files with the collection's "## Art. N" lines (l:tn-local-jocl)."""
from compiler.frontends.scripts import b1

G, U = "ar-Arab/1", "l:tn-local-jocl"
FM = "---\ntitle: قرار\n---\n\n"


def marks(text):
    A = text.encode("utf-8")
    return [(A[a:b].decode("utf-8"), lab.kind, lab.step, lab.label, lab.raw) for a, b, lab in b1.read_marks(G, A, U)]


def test_article_starts_at_printed_designation():
    m = marks(FM + "قرر ما يلي:\n## Art. 1\nالفصل الأول :يفتح امتحان.\n## Art. 2\nالفصل  2 تجرى الامتحانات يوم 5 ماي.\n")
    assert [x[1:] for x in m] == [("heading", "marker", "", "## Art. 1"), ("provision", "art", "1", "الفصل الأول"),
                                  ("heading", "marker", "", "## Art. 2"), ("provision", "art", "2", "الفصل  2")]


def test_reference_line_opens_no_article():
    m = marks(FM + "وعلى القانون وخاصة\n## Art. 29\nالفصل  29 منه.\nقرر ما يلي:\n## Art. 1\nالفصل الأول :يفتح.\n")
    assert [x[3] for x in m if x[1] == "provision"] == ["1"]


def test_body_line_is_an_article_not_a_chapter():
    m = marks(FM + "## Art. 1\nالفصل الأول :يفتح.\nالفصل  : 2 تجرى الامتحانات.\n")
    assert [(x[1], x[3]) for x in m if x[1] != "heading"] == [("provision", "1"), ("provision", "2")]


def test_article_after_a_sentence_end_inside_a_line():
    m = marks(FM + "## Art. 3\nالفصل 3 :تفتح المناظرة.تاريخ فتح المناظرة.الفصل  4 :يجب على المترشحين\n## Art. 5\nالفصل 5 :يرفض.\n")
    assert [x[3] for x in m if x[1] == "provision"] == ["3", "4", "5"]
    assert [x[0] for x in m if x[3] == "4"][0].startswith("الفصل  4")


def test_signing_block_after_last_article():
    m = marks(FM + "## Art. 1\nالفصل الأول :يفتح امتحان.\nالبطان في: 12 ماي 2020\nرئيس بلدية البطان\nواصف المديوني\n")
    assert m[-1][1] == "signature" and m[-1][0] == "البطان في: 12 ماي 2020"


def test_executing_article_is_not_a_signer():
    m = marks(FM + "## Art. 1\nالفصل الأول :يفتح امتحان.\n## Art. 2\nالفصل 2 :\nالكاتب العام للبلدية مكلف بتنفيذ هذا القرار.\nرئيس بلدية البطان\n")
    assert [x[0] for x in m if x[1] == "signature"] == ["رئيس بلدية البطان"]


def test_front_matter_end():
    assert b1._front_end(FM.encode("utf-8")) == len("---\ntitle: قرار\n---\n".encode("utf-8"))
    assert b1._front_end(b"no front matter\n") == 0


def test_printed_forms_of_the_designation():
    assert b1._mg_desig(G, "الفصل الثّاني :تفتح")[:2] == ("الفصل الثّاني", "2")
    assert b1._mg_desig(G, "الفصل–  4 يجب")[:2] == ("الفصل–  4", "4")
    assert b1._mg_desig(G, "الفصل االثاني  :تفتح")[:2] == ("الفصل االثاني", "2")
    assert b1._mg_desig(G, "فصل الأول  :يتم")[:2] == ("فصل الأول", "1")
    assert b1._mg_desig(G, "الفصلين  132 و139") is None


def test_signing_office_with_comma_or_run_together():
    m = marks(FM + "## Art. 1\nالفصل الأول :يفتح امتحان.\n## Art. 2\nالفصل 2 :ينشر هذا القرار.\nالكاتب العام،\nالمكلّف بتسيير شؤون البلدية\n")
    assert [x[0] for x in m if x[1] == "signature"] == ["الكاتب العام،"]
    m = marks(FM + "## Art. 1\nالفصل الأول :يقع ختم الترشحات.\nالمكلف بتسييرالبلدية\n")
    assert [x[0] for x in m if x[1] == "signature"] == ["المكلف بتسييرالبلدية"]
