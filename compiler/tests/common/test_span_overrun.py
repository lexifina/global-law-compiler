from compiler.frontends.common.span_overrun import overruns, summary
from compiler.frontends.common.heading_sets import headings_for


def one(text, **kw):
    data = text.encode("utf-8")
    f = overruns(data, [(0, len(data), "x")], **kw)
    return (f[0].reason, data[:f[0].cut].decode("utf-8")) if f else (None, text)


# Each case: a leaf that runs on into matter that is not its own (patterns from the B1 verdicts of 16 Dec).
def test_fr_title_heading():
    r, own = one("Article 12\nLe présent texte.\nTITRE II\nDispositions finales\n")
    assert r == "heading" and own == "Article 12\nLe présent texte.\n"


def test_fr_closing_formula():
    r, own = one("Article 3\nLe ministre est chargé de l'exécution.\nFait à Paris, le 3 mai 2010.\nJean Dupont\n")
    assert r == "trailing" and own.endswith("exécution.\n")


def test_us_source_note():
    r, own = one("§ 1-301. Definitions.\nIn this chapter ...\nSource: Law 13-25, § 2, 1999.\n")
    assert r == "note" and own.endswith("chapter ...\n")


def test_federal_register_trailer():
    r, _ = one("§ 9.1 Scope.\nThis part applies.\n[FR Doc. 2024-1234 Filed 1-2-24; 8:45 am]\n")
    assert r == "note"


def test_it_place_date_signature():
    r, own = one("Art. 9.\nIl presente decreto entra in vigore.\nNapoli, 15 giugno 2007\nIL PRESIDENTE\nRossi\n")
    assert r == "signature" and own.endswith("in vigore.\n")


def test_hu_heading_with_set():
    t = "24. §\nE törvény a kihirdetését követő napon lép hatályba.\nVI. FEJEZET\n"
    assert one(t)[0] is None or one(t)[0] == "heading"
    assert one(t, headings=headings_for("hu"))[0] == "heading"


def test_clean_leaf_not_flagged():
    assert one("Article 4\nThe Minister may make rules.\n(2) Rules under this article.\n")[0] is None


def test_sentence_starting_with_chapter_word_not_cut():
    assert one("Article 5\nThe rules\nChapter 3 applies to the persons listed in Schedule 1, and to their agents;\n")[0] is None


def test_blank_tail_not_flagged():
    assert one("Article 6\nText.\n\n\n")[0] is None


def test_multi_leaves_and_summary():
    t = "Art. 1\nA.\nTITRE II\nArt. 2\nB.\nSource: x\n".encode()
    a2 = t.index(b"TITRE")
    b = t.index(b"Art. 2")
    f = overruns(t, [(0, a2 + 9, "1"), (b, len(t), "2")])
    assert [x.label for x in f] == ["1", "2"]
    assert summary(f) == {"heading": 1, "note": 1}


# Rule lines (coach 1138b): a gazette fixed-width table or page header after "---" is not a signature block.
def test_rule_then_fixed_width_table_not_signature():
    r, _ = one("§ 32a\nDie Einkommensteuer betraegt:\n---\nbei einem    monatlichen    Familien-\n"
               "einkommen    von           bis\n1 200         1 300         45\n")
    assert r is None


def test_rule_then_gazette_page_header_not_signature():
    r, _ = one("Art. 2\nDieses Gesetz tritt in Kraft.\n---\nNr. 53 - Tag der Ausgabe: Bonn, den 3. Mai 1990\n")
    assert r is None


def test_rule_then_president_is_signature():
    r, own = one("Article 3\nLa présente décision sera publiée.\n---\nLe président,\nR. BADINTER\n")
    assert r == "signature" and own.endswith("publiée.\n")



def test_rule_then_fait_le_is_signature():
    r, _ = one("Article 4\nLe directeur est chargé de l'exécution.\n---\nFait le 15 juin 2011.\nFrançois Fillon\n")
    assert r in ("trailing", "signature")  # close_span takes "Fait le" first


def test_rule_then_initial_surname_is_signature():
    r, _ = one("Article 2\nLe présent arrêté sera publié.\n---\nJ. Toubon\n")
    assert r == "signature"



def test_rule_then_next_document_header_is_rule():
    r, own = one("Sec. 2\nThis rule is effective.\n---\nDEPARTMENT OF AGRICULTURE\n7 CFR Part 955\n")
    assert r == "rule" and own.endswith("effective.\n")


def test_rule_at_end_not_flagged():
    r, _ = one("Art. 1\nText.\n---\n\n")
    assert r is None


# Lebanese decrees: a rule line then the place-date and signer is a signature, not "rule" (n:lb).
def test_lb_rule_then_place_date_is_signature():
    r, own = one("المادة 2\nينشر هذا القرار.\n---\nبيروت, في 18 نيسان 1996\nمدير عام الاقتصاد والتجارة\n", langs=["ar"])
    assert r == "signature" and own.endswith("القرار.\n")


def test_lb_rule_then_sader_an_is_signature():
    r, own = one("المادة 2\nيعمل به.\n---\nصدر عن بيروت\nفي 28/2/1956\nالقاضي العقاري\n", langs=["ar"])
    assert r == "signature" and own.endswith("به.\n")


def test_lb_rule_then_sana_year():
    r, _ = one("المادة 5\nيعمل به.\n---\nبيروت في 8 ايار سنة 1954\nالامضاء: كميل شمعون\n", langs=["ar"])
    assert r == "signature"


# IL Reshumot: a rule line then the passage note "* התקבל בכנסת ..." is a note, cut at the rule line.
def test_il_passage_note_takes_rule_line():
    r, own = one("3. תחילתו של חוק זה ביום פרסומו.\n__________\n* התקבל בכנסת ביום ב\x27 בניסן התשס\"ז\n")
    assert r == "note" and own == "3. תחילתו של חוק זה ביום פרסומו.\n"


def test_notes_block_after_rule_is_note():
    r, own = one("Sec. 1. Text.\n---\n**Notes**\n139 Added, Bill No. 010595.\n")
    assert r == "note" and own == "Sec. 1. Text.\n"
