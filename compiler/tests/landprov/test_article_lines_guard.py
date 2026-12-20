"""The article lines take over from the engine's splitter only when article lines 1, 2, ... really stand before
the splitter's first body chunk. With no article line before it the splitter's split stays:
(a) a Mexican regulation whose first article is "ARTICULO 1o." and which ends in transitory articles I and II
    (San Luis Potosi, scjn-17790): the transitory articles stay provisions, never text of the last article;
(b) a regulation whose printed contents carry a line "Article 16. ..." that the splitter takes as its first
    body chunk (Afghanistan, counter financing of terrorism regulations): articles 1 to 15 stay provisions;
(c) articles 1 to 6 held in the splitter's preamble chunk are still split by their lines (test_tr_madde)."""
from _lp_util import build, text, kind

ES_HEAD = ["---", "title: REGLAMENTO DE LA LOTERIA", "---", "", "# REGLAMENTO DE LA LOTERIA", "",
           "Al margen un sello que dice: Poder Ejecutivo del Estado.", "", "DECRETO No. 14", "",
           "EL GOBERNADOR CONSTITUCIONAL DEL ESTADO, A SUS HABITANTES, SABED:", ""]
ES_BODY = ["La administración de la Lotería estará encomendada a un Consejo de tres personas.",
           "El Consejo nombrará un Director y fijará su remuneración mensual.",
           "El Interventor vigilará los sorteos y firmará las actas de cada uno.",
           "Los sorteos serán públicos y se celebrarán en el lugar que fije el Consejo."]
ES_TRANS = ["Este Reglamento comenzará a regir desde la fecha de su publicación.",
            "Se derogan las disposiciones que se opongan al presente Reglamento."]


def _es():
    out = list(ES_HEAD) + ["### CAPITULO I. De la Dirección", ""]
    for i, t in enumerate(ES_BODY, 1):
        if i == 3:
            out += ["### CAPITULO II. Del Interventor", ""]
        out += ["###### ARTICULO %d%s." % (i, "o" if i < 3 else ""), "", t, ""]
    out += ["### CAPITULO III", "", "## Artículos Transitorios", ""]
    for r, t in zip(("I", "II"), ES_TRANS):
        out += ["###### ARTICULO %s." % r, "", t, ""]
    return "\n".join(out + ["Sufragio Efectivo. No Reelección.", "", "El Gobernador Constitucional del Estado."]) + "\n"


EN_ART = ["Basis", "Purpose", "Definitions", "Designations", "Publication", "Delisting"]


def _en():
    out = ["          Counter Financing Regulations", "", "", "Contents",
           " Chapter 1 ....................................................................",
           "   Article 3. Definitions .................................................... 1",
           " Chapter 2 ....................................................................",
           " Authorization to access frozen property of designated persons............... 10",
           "   Article 16. Authorization to access frozen property to handle expenditure . 10",
           " Chapter 3 ....................................................................",
           "   Miscellaneous Provisions................................................... 13", "",
           "                              2", "", "", "          Counter Financing Regulations", "",
           "                 Chapter 1", "", "             General Provision"]
    for i, t in enumerate(EN_ART, 1):
        out += ["Article %d. %s" % (i, t),
                "This article states the rule on %s of these regulations and binds every reporting entity." % t.lower(),
                ""]
    return "\n".join(out) + "\n"


def _paths(txt, md):
    from compiler.frontends.landprov import adapter
    return [c["path"][0] for c in adapter.split_text(txt.split("\n"), first_line=1, md_only=md)]


def test_fixtures_are_split_by_the_engine_as_the_sources_are():
    es = _paths(_es(), True)
    assert es[0].startswith("pre") and es[1] == "art:1o" and es[-2:] == ["art:i", "art:ii"], es
    en = _paths(_en(), False)
    assert en[0].startswith("pre") and en[1] == "art:16" and en[2:4] == ["art:1", "art:2"], en


def test_transitory_articles_stay_provisions():
    out = build({"scjn-1.md": _es().encode()}, 6, single="scjn-1.md", unit="s:test-mx")
    prov = kind(out, "provision")
    assert len(prov) == 6, [p.get("label_raw") for p in prov]
    last_numbered = text(out, prov[3])
    assert ES_BODY[3] in last_numbered and "ARTICULO I." not in last_numbered and ES_TRANS[0] not in last_numbered
    assert ES_TRANS[0] in text(out, prov[4]) and ES_TRANS[1] in text(out, prov[5])
    assert out["_stats"].get("article_lines_over_splitter", 0) == 0


def test_a_contents_line_taken_as_first_chunk_does_not_merge_the_articles():
    out = build({"body.txt": _en().encode()}, 7, unit="n:test-af", stated_pre=1)
    prov = kind(out, "provision")
    texts = [text(out, p) for p in prov]
    for i, t in enumerate(EN_ART, 1):
        own = [x for x in texts if x.lstrip().startswith("Article %d. %s" % (i, t))]
        assert len(own) == 1, (i, [x[:30] for x in texts])
        assert all("Article %d. " % j not in own[0] for j in range(1, 7) if j != i)
    assert out["_stats"].get("article_lines_over_splitter", 0) == 0
