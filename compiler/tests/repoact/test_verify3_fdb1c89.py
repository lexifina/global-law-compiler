"""V3 fresh draws on fdb1c89 (B1 .3/.7): closing matter, history source lists, division gaps
and forward captions. Each case is cut down from the held text named in the test."""
from compiler.frontends.repoact import adapter


def _lay(src):
    lines, _, _, _, chunks, _ = adapter.layout(src, None)
    return lines, chunks


def _owner(lines, chunks, prefix):
    i = next(i for i, x in enumerate(lines) if x.strip().startswith(prefix))
    own = [c for c in chunks if c["a"] <= i < c["b"]]
    return [(adapter._kind(c["path"]), c["path"]) for c in own]


def test_hu_place_date_then_signers_and_certification():
    # l:hu-kecskemet/acts/rendelet/2013/3 (#552)
    src = ("## 1. §\n\nA.\n\n## 2. §\n\nB.\n\n## 3. §\n\n\nEz a rendelet a kihirdetését követő napon lép hatályba.\n\n"
           "Kecskemét, 2013. február 14.\n\n\n    Dr. A. B.                                      Dr. C. D.\n"
           "      polgármester                                            jegyző\n\n\nZÁRADÉK:\n\n"
           "A rendelet kihirdetése a mai napon a Polgármesteri Hivatal hirdetőtábláján való\n"
           "kifüggesztéssel megtörtént.\n\nKecskemét, 2013. február 14.\nDr. C. D.\njegyző\n")
    lines, cs = _lay(src)
    assert _owner(lines, cs, "Ez a rendelet")[0] == ("provision", ["par:3"])
    for p in ("Kecskemét", "polgármester", "ZÁRADÉK", "A rendelet kihirdetése", "jegyző"):
        assert _owner(lines, cs, p)[0][0] == "furniture", p


def test_cz_dotted_rule_then_signatures():
    # l:cz/local/jihomoravsky/obec-kobylnice/2023/3 (#448)
    src = ("Článek 4\n\nZrušovací ustanovení\n\nZrušuje se vyhláška.\n\nČlánek 5\n\nÚčinnost\n\n"
           "Tato obecně závazná vyhláška nabývá účinnosti dnem 29. 4. 2023.\n\n…………………………\n\n"
           "Bc. M. U.\n\nstarosta\n\n…………………………\n\nIng. M. Z.\n\nmístostarostka\n")
    lines, cs = _lay(src)
    assert _owner(lines, cs, "Tato obecně")[0] == ("provision", ["art:5"])
    for p in ("…", "Bc. M.", "starosta", "Ing. M.", "místostarostka"):
        assert _owner(lines, cs, p)[0][0] == "furniture", p


def test_cz_dots_inside_body_stay():
    src = ("Článek 1\n\nA.\n\nČlánek 2\n\nPoplatek činí …………………………\n\nTato vyhláška nabývá účinnosti dnem vyhlášení "
           "a platí pro celé území obce včetně všech jejích místních částí a osad.\n")
    lines, cs = _lay(src)
    assert _owner(lines, cs, "Tato vyhláška")[0] == ("provision", ["art:2"])


def test_us_dc_repealed_then_bare_source_bullets():
    # s:us-dc/code/title-7/7-533.02 (#879)
    src = ("# D.C. Code § 7-533.02. Senior Dental Services Program.\n\nRepealed.\n\nSource:\n"
           "- June 5, 2018, D.C. Law 22-108, § 3, 65 DCR 3806\n- Sept. 21, 2022, D.C. Law 24-167, § 7062, 69 DCR 009223\n")
    lines, cs = _lay(src)
    assert _owner(lines, cs, "Repealed.")[0][0] == "provision"
    assert _owner(lines, cs, "Source:")[0] == ("note", ["note:source"])
    assert _owner(lines, cs, "- Sept.")[0] == ("note", ["note:source"])


def test_us_bare_source_needs_only_bullets():
    src = ("# D.C. Code § 1-1. Title.\n\nText of the section.\n\nSource:\n- June 5, 2018, D.C. Law 22-108\n"
           "More operative text after the list that is not a bullet.\n")
    lines, cs = _lay(src)
    assert _owner(lines, cs, "Source:")[0][0] == "provision"


def test_cz_part_gap_paragraph_and_forward_caption():
    # l:cz/local/jihomoravsky/statutarni-mesto-brno/2001/20 (#463), cut down
    arts = "".join("ČLÁNEK %d - NÁZEV %d\n\n[1] Text článku %d.\n\n" % (n, n, n) for n in range(1, 6))
    src = ("ČÁST I. ÚZEMÍ MĚSTA\n\n" + arts + "ČÁST II. PŮSOBNOSTI MĚSTA\n\n"
           "Působnosti, které nejsou vymezeny v této části Statutu, zůstávají v působnosti města.\n\n"
           "ÚZEMNÍ ROZVOJ A VÝSTAVBA\n\nČLÁNEK 6 - PŮSOBNOST MĚSTA\n\n[1] Samostatná působnost.\n\n"
           "BYDLENÍ\n\nČLÁNEK 7 - BYDLENÍ MĚSTA\n\n[1] Text.\n")
    lines, cs = _lay(src)
    assert _owner(lines, cs, "ÚZEMNÍ ROZVOJ")[0][1] == ["art:6"]
    assert _owner(lines, cs, "BYDLENÍ")[0][1] == ["art:7"]
    assert _owner(lines, cs, "[1] Text článku 5")[0][1] == ["art:5"]
    k, p = _owner(lines, cs, "Působnosti, které")[0]
    assert k == "paragraph" and p == ["intro:1"]
    c = next(c for c in cs if c["path"] == ["intro:1"])
    assert c["context"] == ["part:ii"]

    from .test_repoact import bundle, rec, all_pass
    data = src.encode()
    b, [(_, st)] = bundle([(rec("intro", unit="l:cz"), data)])
    all_pass(b)
    assert st["provisions"] == 7
    nodes = list(b.rows("node"))
    assert [n["ext"]["path"] for n in nodes if n["kind"] == "provision"] == [[f"art:{i}"] for i in range(1, 8)]
    para, = [n for n in nodes if n["kind"] == "paragraph"]
    assert para["label_source"] == "counted" and not para.get("label_raw")
    assert next(n["kind"] for n in nodes if n["node_key"] == para["parent_key"]) == "division"
    (_, a, e, _), = para["segments"]
    assert data[a:e].decode() == next(t for t in lines if t.startswith("Působnosti, které"))
    # the division heading is the title line only
    assert not any(c["a"] <= lines.index("ČÁST II. PŮSOBNOSTI MĚSTA") < c["b"] for c in cs)


def test_hu_unnumbered_caption_binds_forward():
    # 2:hu-kozlony/magyar-kozlony/2005/89/19-52-2005-gkm-rendelet (#513), cut down
    src = ("A miniszter rendelete\n\n1. §\nA.\n2. §\nB.\n3. §\nAz R. kiegészül:\n„(7) A díj 5%-át a\n"
           "ütemezésben.”\n\nZáró rendelkezések\n4. §\nE rendelet 2005. augusztus 1-jén lép hatályba.\n")
    lines, cs = _lay(src)
    assert _owner(lines, cs, "Záró rendelkezések")[0][1] == ["par:4"]
    assert _owner(lines, cs, "ütemezésben")[0][1] == ["par:3"]


def test_cz_dotted_blank_before_short_operative_text_stays():
    src = "Článek 1\nA.\n\nČlánek 2\n\nPodpis\n…………………\n\nPoplatek činí 100 Kč.\n"
    lines, cs = _lay(src)
    assert _owner(lines, cs, "Poplatek")[0] == ("provision", ["art:2"])


def test_empty_source_and_running_prose_stay():
    s = "# D.C. Code § 1-1. Title.\n\nText of the section.\n\nSource:\n"
    for suffix in ("", "This is the source of the funds.\n"):
        lines, cs = _lay(s + suffix)
        assert _owner(lines, cs, "Source:")[0][0] == "provision"


def _gr(numbers, extra=""):
    # Outer law and TOC of incorporated instrument. As in the GR text-layer case,
    # only a damaged recital and a reference, not the incorporated articles, survive.
    return ("ΝΟΜΟΣ 1\n\nΠΙΝΑΚΑΣ ΠΕΡΙΕΧΟΜΕΝΩΝ\nΆρθρο πρώτο Κύρωση\n" +
            "".join(f"Άρθρο {n} Τίτλος\n" for n in numbers) +
            "Άρθρο δεύτερο Έναρξη\nΆρθρο πρώτο\nΚύρωση\n" +
            "Κυρώνεται η Σύμβαση, της οποίας το κείμενο έχει ως εξής: " * 6 + "\n\n" + extra +
            "Tric; Ku(3ipvriaric; rric; EMriv1K11c; Aµuvoc;\n" * 12 +
            "Άρθρο δεύτερο\nΈναρξη\nΗ ισχύς του νόμου αρχίζει από το άρθρο 13 αυτού.\n"
            "Παραγγέλλομε τη δημοσίευση του παρόντος στην Εφημερίδα της Κυβερνήσεως.\n"
            "Αθήνα, 22 Μαΐου 2025\nΟ Πρόεδρος της Δημοκρατίας\nΟι Υπουργοί\n")


def test_missing_incorporated_bodies_are_a_count_exception_not_synthetic_articles():
    from compiler.tests.repoact.test_verify3_fixes import nodes
    out, st = nodes(_gr(range(1, 15)))
    assert st["provisions"] == 2
    [gap] = [n for kind, _, n in out if kind == "unparsed"]
    assert gap["ext"]["count_exception"] == {
        "basis": "contents_only_incorporated_articles", "toc_outer": 2,
        "toc_incorporated": 14, "observed_outer": 2, "observed_incorporated": 0}
    assert st["count_exception"] == gap["ext"]["count_exception"]


def test_incomplete_toc_or_visible_article_not_certified_missing():
    from compiler.tests.repoact.test_verify3_fixes import nodes
    for src in (_gr([1, 3]), _gr([1, 2], "Άρθρο 1\nΤα μέρη συμφωνούν.\n")):
        out, st = nodes(src)
        assert "count_exception" not in st
        assert not any("count_exception" in n["ext"] for k, _, n in out if k == "unparsed")


def test_gr_promulgation_followed_by_signatures_is_furniture():
    lines, cs = _lay(_gr(range(1, 4)))
    assert _owner(lines, cs, "Η ισχύς")[0][1] == ["art:2"]
    for prefix in ("Παραγγέλλομε", "Αθήνα,", "Οι Υπουργοί"):
        assert _owner(lines, cs, prefix)[0][0] == "furniture"
