"""ADAPTER 0.1.12 (V5 preliminary B1.7 on b1v4 316e452f): four spot nodes, rebuilt as synthetic text.
#14 1c0a4cdc: the last word of a wrapped sentence at a page edge ("Government.") is text, not a running head.
#20 94b9685f: "Section - 6." in a repeal schedule is a table cell, not a division.
#10 dc2bd565: a title-case "First Schedule" over "(see section 43)" opens an annex.
#30 26b5de03: "Appendix IV Permit to Fly ... (CAA Form 20b)" opens an annex; its form fields are not sections."""
from compiler.frontends.pdffam import adapter as A


def _pages(pages):
    t, pm, off = b"", [], 0
    for k, lines in enumerate(pages, 1):
        b = ("\n".join(lines) + "\n").encode()
        pm.append((k, off, off + len(b)))
        t += b
        off += len(b)
    return t, pm


def _chain(root, a):
    out = []

    def walk(n, path):
        if any(x <= a < y for x, y in n.lines):
            out.append([n] + path)
        for c in n.children:
            walk(c, [n] + path)
    walk(root, [])
    return [[(x.kind, x.label) for x in p] for p in out]


def _sec(k, s):
    """a numbered section of two lines (one-line items on consecutive lines read as a contents list)"""
    return ["%d. %s" % (k, s), "and the officer shall record the matter in the register kept for it."]


def _provs(root):
    out = []

    def walk(n):
        if n.kind == "provision":
            out.append(n.label)
        for c in n.children:
            walk(c)
    walk(root)
    return out


def test_sentence_end_at_page_edge_is_text():
    pages = []
    for k, w in enumerate(["first", "second", "third", "fourth", "fifth", "sixth"], 1):
        pages.append(["%d. The %s rule applies to every servant of the State in the ordinary way," % (k, w),
                      "and the officer shall record the %s matter in the register kept for it by the Board." % w,
                      "The servant shall not make any %s statement which is capable of embarrassing the Federal or "
                      "any Provincial" % w, "Government.", str(k)])
    t, pm = _pages(pages)
    root, st = A.build(t, pm)
    assert not st.get("shallow")
    a = t.index(b"Government.")
    ch = _chain(root, a)[0]
    assert ch[0][0] in ("provision", "paragraph") and all(k != "furniture" for k, _ in ch)
    assert _provs(root) == ["%d." % k for k in range(1, 7)]
    assert _chain(root, t.index(b"\n6\n") + 1)[0][0][0] == "furniture"


def test_section_dash_cell_in_schedule_is_text():
    lines = (["THE TEST ACT, 1914"] + _sec(1, "This Act may be called the Test Act,") + _sec(2, "It extends to the whole Province,")
             + _sec(3, "The Acts in the Schedule are repealed,")
             + ["SCHEDULE", "ACTS REPEALED", "The Excise Act, 1863", "The whole.", "The Tariff Act, 1894", "Section \u2013 6.",
                "The Excise Act, 1896", "The whole."])
    t, pm = _pages([lines])
    root, st = A.build(t, pm)
    assert not st.get("shallow")
    ch = _chain(root, t.index("Section \u2013 6.".encode()))[0]
    assert ch[0][0] == "paragraph" and ("annex", "SCHEDULE") in ch
    assert all(k != "division" for k, _ in ch)
    assert _provs(root) == ["1.", "2.", "3."]


def test_title_case_schedule_with_see_section():
    lines = (["THE TEST WATER ACT, 2020"] + _sec(1, "This Act may be called the Test Water Act,")
             + _sec(2, "The Authority may issue approvals,") + _sec(3, "Approvals are listed in the First Schedule,")
             + ["First Schedule", "(see section 3)", "Sr.", "1. Approval of a water plan", "2. Approval of a tariff",
                "3. Approval of a licence"])
    t, pm = _pages([lines])
    root, st = A.build(t, pm)
    assert not st.get("shallow")
    ch = _chain(root, t.index(b"3. Approval of a licence"))[0]
    assert ("annex", "First Schedule") in ch and ch[0][0] != "provision"
    assert _provs(root) == ["1.", "2.", "3."]


def test_title_case_mention_alone_is_not_a_head():
    lines = (["THE TEST ACT, 2020", "1. The fees are set out in the", "First Schedule",
              "and the officer shall record the matter in the register kept for it."]
             + _sec(2, "The Authority may revise them,") + _sec(3, "This Act comes into force at once,"))
    t, pm = _pages([lines])
    root, st = A.build(t, pm)
    assert _provs(root) == ["1.", "2.", "3."]
    assert not any(n.kind == "annex" for n in root.children)


def test_titled_appendix_closes_numbered_body_and_form_fields():
    lines = (["CIVIL AVIATION REGULATIONS"] + _sec(1, "These Regulations apply to aircraft,")
             + _sec(2, "A permit to fly is required,") + _sec(3, "The Authority issues the permit,")
             + ["Appendix IV Permit to Fly Issued by Approved Organisations (CAA Form 20b)", "PERMIT TO FLY",
                "1. Nationality & Registration Marks:", "2. Aircraft Manufacturer/type:", "3. Serial No:",
                "4. The permit covers:", "5. Holder:"])
    t, pm = _pages([lines])
    root, st = A.build(t, pm)
    assert not st.get("shallow")
    ch = _chain(root, t.index(b"3. Serial No:"))[0]
    assert ch[0][0] != "provision" and ch[-2][0] == "annex"
    assert _provs(root) == ["1.", "2.", "3."]


def test_appendix_reference_is_not_a_head():
    lines = (["CIVIL AVIATION REGULATIONS", "1. These Regulations apply to aircraft and to the forms set out in",
              "Appendix IV Permit to Fly Issued by Approved Organisations",
              "and the officer shall record the matter in the register kept for it."]
             + _sec(2, "A permit to fly is required,") + _sec(3, "The Authority issues the permit,"))
    t, pm = _pages([lines])
    root, st = A.build(t, pm)
    assert _provs(root) == ["1.", "2.", "3."]
    assert not any(n.kind == "annex" for n in root.children)


def _br_pages(title, art_line):
    body = ["Art. 1º Esta Lei Complementar institui o Comitê Gestor do Imposto sobre Bens e Serviços e dispõe",
            "sobre a sua organização e o seu funcionamento, na forma prevista nos termos da Constituição.",
            "Art. 2º O Comitê Gestor tem sede e foro no Distrito Federal e atuará de forma integrada com os",
            "entes federativos, observados os princípios da legalidade e da publicidade.",
            "Seção II",
            title,
            art_line,
            "regulamento comum, observado o disposto nesta Lei Complementar e na legislação aplicável.",
            "Art. 4º Compete ao Comitê Gestor editar o regulamento único do imposto e uniformizar a sua",
            "interpretação e aplicação, observado o disposto nesta Lei Complementar."]
    return _pages([body])


def test_article_after_long_title_is_a_provision():
    """B1.3 (V5 on b1v4, BR e6b6a9e20e Art. 3º): an article after a title-case section title of 60+ characters
    with no closing punctuation starts a provision."""
    t, pm = _br_pages("Das Diretrizes para a Fiscalização, o Lançamento e a Cobrança Integrada do IBS",
                      "Art. 3º Os Estados, o Distrito Federal e os Municípios exercerão a fiscalização nos termos do")
    root, st = A.build(t, pm)
    assert not st.get("shallow")
    ps = _provs(root)
    assert any(" 3" in " " + p for p in ps), ps
    a = t.index("Art. 3º".encode())
    assert any(ch[0][0] == "provision" for ch in _chain(root, a))


def test_capitals_title_then_articulo_is_a_provision():
    """B1.3 (GT b79e14154d Artículo 5): an article after a title in capitals starts a provision."""
    body = ["Artículo 1. Objeto. La presente ley tiene por objeto regular el régimen de las entidades",
            "públicas y su relación con los particulares, de conformidad con la Constitución.",
            "Artículo 2. Ámbito. Las disposiciones de esta ley se aplican a todas las entidades del Estado.",
            "Artículo 3. Principios. La administración se rige por los principios de legalidad y eficacia.",
            "Artículo 4. Definiciones. Para los efectos de esta ley se entiende por entidad toda institución",
            "DE LOS ÓRGANOS DE DIRECCIÓN, ADMINISTRACIÓN Y CONTROL DE LAS ENTIDADES PÚBLICAS DEL ESTADO",
            "Artículo 5. Las entidades públicas contarán con un órgano de dirección integrado por los",
            "miembros que designe la ley de su creación, quienes ejercerán sus funciones con independencia.",
            "Artículo 6. Atribuciones. Corresponde al órgano de dirección aprobar el presupuesto anual."]
    t, pm = _pages([body])
    root, st = A.build(t, pm)
    ps = _provs(root)
    assert any(" 5" in " " + p for p in ps), ps


def test_wrapped_citation_after_title_case_line_stays_text():
    """negative: "art. 5º desta Lei" (lower-case text) after a title-case wrapped line is a citation, not a start."""
    t, pm = _br_pages("Das Diretrizes para a Fiscalização, o Lançamento e a Cobrança Integrada do IBS",
                      "Art. 3º Os Estados, o Distrito Federal e os Municípios exercerão a fiscalização nos termos do")
    t2 = t.replace("regulamento comum".encode(), "Regulamento Geral da Fiscalização e Cobrança Integrada do Imposto".encode())
    t2 = t2.replace("Art. 4º Compete".encode(), "art. 5º desta Lei Complementar, e".encode())
    pm2 = [(1, 0, len(t2))]
    root, st = A.build(t2, pm2)
    ps = _provs(root)
    assert not any(" 5" in " " + p for p in ps), ps


def _ch2(second):
    body = ["THE TEST ACT, 1914", "", "CHAPTER I.", "PRELIMINARY.", "1. This Act may be called the Test Act.",
            "2. In this Act the words have their meaning.", "", "CHAPTER II.", second,
            "at least 56 days in advance of the effective date. This should be applied to the",
            "establishment of, and premeditated major changes in, the circumstances listed",
            "3. Every person shall keep accounts as prescribed.", "4. The Government may make rules."]
    t = ("\n".join(body) + "\n").encode()
    return t, A.build(t, [(1, 0, len(t))])[0]


def test_heading_title_stops_at_item_and_sentence_lines():
    """B1.7 #28 (a9b0ec78 p30): after a chapter head the item "g) Whenever ..." and the sentence lines after it are
    body text, not further lines of the heading's title."""
    t, root = _ch2("g) Whenever major changes are planned and where advance notice is desirable")
    for w in (b"g) Whenever", b"at least 56"):
        a = t.index(w)
        assert any(ch[1][0] == "division" for ch in _chain(root, a)), _chain(root, a)
        assert all(ch[0][0] != "heading" for ch in _chain(root, a)), (w, _chain(root, a))


def test_title_case_second_line_stays_in_heading():
    """the guard keeps a real title line: "CHAPTER II." over "Aeronautical Information Services and Charts"."""
    t, root = _ch2("Aeronautical Information Services and Charts")
    a = t.index(b"Aeronautical Information")
    assert any(ch[0][0] == "heading" for ch in _chain(root, a)), _chain(root, a)
    a = t.index(b"at least 56")
    assert all(ch[0][0] != "heading" for ch in _chain(root, a)), _chain(root, a)


def _am(num_line):
    body = ["\u0540\u0531\u0545\u0531\u054d\u054f\u0531\u0546\u053b \u0540\u0531\u0546\u0550\u0531\u054a\u0535\u054f\u0548\u0552\u0539\u0545\u0531\u0546 \u053f\u0531\u054c\u0531\u054e\u0531\u0550\u0548\u0552\u0539\u0545\u0548\u0552\u0546",
            "\u0548 \u0550 \u0548 \u0547 \u0548\u0552 \u0544", "8 \u0570\u0578\u056f\u057f\u0565\u0574\u0562\u0565\u0580\u056b 2026 \u0569\u057e\u0561\u056f\u0561\u0576\u056b N", num_line,
            "\u00ab\u0540\u0531\u0545\u0531\u054d\u054f\u0531\u0546\u053b \u0540\u0531\u0546\u0550\u0531\u054a\u0535\u054f\u0548\u0552\u0539\u0545\u0531\u0546 2026 \u0539\u054e\u0531\u053f\u0531\u0546\u053b \u054a\u0535\u054f\u0531\u053f\u0531\u0546 \u0532\u0545\u0548\u0552\u054b\u0535\u053b",
            "\u0544\u0531\u054d\u053b\u0546\u00bb \u0555\u0550\u0535\u0546\u0554\u0548\u0552\u0544 \u0553\u0548\u0553\u0548\u053d\u0548\u0552\u0539\u0545\u0548\u0552\u0546\u0546\u0535\u0550 \u053f\u0531\u054f\u0531\u0550\u0535\u053c\u0548\u0552 \u0544\u0531\u054d\u053b\u0546",
            "\u0542\u0565\u056f\u0561\u057e\u0561\u0580\u057e\u0565\u056c\u0578\u057e \u00ab\u0546\u0578\u0580\u0574\u0561\u057f\u056b\u057e \u056b\u0580\u0561\u057e\u0561\u056f\u0561\u0576 \u0561\u056f\u057f\u0565\u0580\u056b \u0574\u0561\u057d\u056b\u0576\u00bb \u0585\u0580\u0565\u0576\u0584\u056b 33-\u0580\u0564",
            "1. \u0540\u0561\u0575\u0561\u057d\u057f\u0561\u0576\u056b \u0540\u0561\u0576\u0580\u0561\u057a\u0565\u057f\u0578\u0582\u0569\u0575\u0561\u0576 2026 \u0569\u057e\u0561\u056f\u0561\u0576\u056b \u057a\u0565\u057f\u0561\u056f\u0561\u0576 \u0562\u0575\u0578\u0582\u057b\u0565\u056b \u0574\u0561\u057d\u056b\u0576",
            "2. \u054d\u0578\u0582\u0575\u0576 \u0578\u0580\u0578\u0577\u0578\u0582\u0574\u0576 \u0578\u0582\u056a\u056b \u0574\u0565\u057b \u0567 \u0574\u057f\u0576\u0578\u0582\u0574 \u057a\u0561\u0577\u057f\u0578\u0576\u0561\u056f\u0561\u0576 \u0570\u0580\u0561\u057a\u0561\u0580\u0561\u056f\u0574\u0561\u0576\u0568 \u0570\u0561\u057b\u0578\u0580\u0564\u0578\u0572 \u0585\u0580\u057e\u0561\u0576\u056b\u0581:"]
    t = ("\n".join(body) + "\n").encode()
    return t, A.build(t, [(1, 0, len(t))])[0]


def test_decree_number_rest_and_title_stay_in_heading():
    """B1.7 #4 (3889e1ed, AM): "... 2026 \u0569\u057e\u0561\u056f\u0561\u0576\u056b N" / "1460 - \u0546": the number's rest and the capitals
    title after it belong to the instrument heading; the preamble starts at the sentence after the title."""
    t, root = _am("1460 - \u0546")
    h = root.children[0]
    assert h.kind == "heading"
    a = t.index("1460".encode())
    b = t.index("\u0544\u0531\u054d\u053b\u0546\u00bb".encode())
    assert any(x <= a < y for x, y in h.lines) and any(x <= b < y for x, y in h.lines)
    c = t.index("\u0542\u0565\u056f\u0561".encode())
    assert not any(x <= c < y for x, y in h.lines)


def test_head_unchanged_without_number_rest():
    """without the split number the heading keeps its first three lines."""
    t, root = _am("\u0547\u0561\u0580\u0578\u0582\u0576\u0561\u056f\u0565\u056c\u0578\u057e \u0576\u0561\u056d\u0578\u0580\u0564 \u0578\u0580\u0578\u0577\u0578\u0582\u0574\u0568")
    assert len(root.children[0].lines) == 3


def _notes_pages(folios):
    pages = []
    for k in range(1, 7):
        p = [_sec(k, "The %d rule applies to every dealer licensed under this Act." % k)[0],
             "and the officer shall record the matter in the register kept for it by the Board."]
        if k == 3:
            p += ["Substituted vide Khyber Pakhtunkhwa Act No. IV of 2011", "4",
                  "Substituted vide Khyber Pakhtunkhwa Act No. IV of 2011", "5"]
        if k == 4:
            p = ["9"] + p
        if folios:
            p.append(str(k))
        pages.append(p)
    return _pages(pages)


def test_amendment_marker_digits_at_page_edge_are_text():
    """#1 05a9023a: "4" / "5" after revision notes at a page foot, "9" at the next page top, no folio run."""
    t, pm = _notes_pages(False)
    lines = A.lines_of(t)
    furn = {lines[i][2] for i in A.furniture_lines(lines, pm)}
    assert not furn & {"4", "5", "9"}
    root, st = A.build(t, pm)
    for d in (b"\n5\n", b"\n4\n"):
        a = t.index(d) + 1
        assert all(k != "furniture" for p in _chain(root, a) for k, _ in p)


def test_page_folios_stay_furniture_beside_notes():
    t, pm = _notes_pages(True)
    lines = A.lines_of(t)
    fi = A.furniture_lines(lines, pm)
    folio = {(A.page_index(pm)(lines[i][0]), lines[i][2]) for i in fi}
    assert {(k, str(k)) for k in range(1, 7)} <= folio


def _pk_contents_act():
    """pk-kp 0cbf2c14 shape: a contents list (number line, then title), PREAMBLE, sections 1-4, two schedules
    numbering their own items from 1."""
    toc = ["THE FINANCE ACT, 1974.", "ACT NO. III OF 1974.", "CONTENTS.", "", "PREAMBLE", "SECTIONS:"]
    for k, s in enumerate(["Short title and commencement.", "Definitions.", "Cinema tax.", "Power to make rules."], 1):
        toc += ["%d." % k, "", s, ""]
    body = ["THE FINANCE ACT, 1974.", "AN", "ACT", "to continue and levy certain taxes.", "",
            "WHEREAS it is expedient to continue and levy certain taxes;", "", "Preamble.", "",
            "It is hereby enacted as follows\u2014"]
    for k in range(1, 5):
        body += ["%d." % k, "(1) This section provides for the matter numbered %d in the register." % k,
                 "(2) The officer shall record the matter in the register kept for it."]
    sch = ["FIRST SCHEDULE", "[See section 3]", "1. Cinema of the first class in a city area.",
           "2. Cinema of the second class in any other area.", "SECOND SCHEDULE", "[See section 4]",
           "1. Fee for a licence to drive a motor vehicle.", "2. Fee for the renewal of such a licence."]
    return _pages([toc, body, sch])


def test_contents_end_and_body_start_unchanged_by_heading_title_rule():
    """regression of 0.1.12 WIP (c6df41f): the heading-title body-line pattern shadowed the contents BODY_START
    pattern; the contents list then ran to the schedules and sections 1-4 were lost (B1.4 pk-kp 185/191)"""
    t, pm = _pk_contents_act()
    root, st = A.build(t, pm)
    top = [c for c in root.children if c.kind == "provision"]
    assert [p.label for p in top] == ["1.", "2.", "3.", "4."]
    assert t[top[0].span()[0]:].startswith(b"1.\n(1) This section")
    assert [c.label for c in root.children if c.kind == "annex"] == ["FIRST SCHEDULE", "SECOND SCHEDULE"]
    assert A.BODY_START.match("It is hereby enacted as follows") or A.BODY_START.match("PREAMBLE")
