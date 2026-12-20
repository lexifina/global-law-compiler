"""FX13 courts CZ: running heads are furniture, Stručné odůvodnění opens the reasons, run-in operative points open,
lines opening with a comma, a bracket or a section sign after an unfinished line go on with the sentence."""
from compiler.frontends.courts import adapter, ident

LONG = ("Ústavní soud rozhodl v senátě o ústavní stížnosti stěžovatele proti rozhodnutí Okresního soudu v Praze "
        "ze dne 1. 2. 1998, takto:\n")


def build(tmp_path, court, text, case=""):
    out = {}
    row = dict(decision_id="doc", source="snapshot commit " + "a" * 40, case_number=case)
    raw = text.encode()
    adapter.emit(out, court, row, "doc.txt", raw, ident.Minter(str(tmp_path / "r")), "test")
    return raw, out["node"]


def view(raw, nodes, kinds=("paragraph", "furniture", "heading")):
    """(kind, label, own text pieces): a node's segments minus its children's."""
    kids = {}
    for n in nodes:
        kids.setdefault(n["parent_key"], []).extend((a, b) for _, a, b, *_ in n["segments"])
    out = []
    for n in nodes:
        if n["kind"] not in kinds:
            continue
        own = []
        for _, a, b, *_ in n["segments"]:
            for x, y in sorted(kids.get(n["node_key"], [])):
                if a <= x and y <= b:
                    own.append(raw[a:x].decode().strip())
                    a = y
            own.append(raw[a:b].decode().strip())
        out.append((n["kind"], n.get("label_raw"), [w for w in own if w]))
    return out


def test_running_head_is_furniture_inside_a_sentence(tmp_path):
    text = ("I. ÚS 57/98\nUSNESENÍ\n" + LONG + "Návrh se odmítá.\nOdůvodnění:\n"
            "Stěžovatel požaduje i další nemovitosti, které byly uvedeny v\n1\nI. ÚS 57/98\n"
            "přiloženém výpisu z pozemkové knihy.\nDalší odstavec.\n")
    raw, nodes = build(tmp_path, "cz-us", text, "I.ÚS 57/98")
    v = view(raw, nodes)
    assert ("paragraph", None, ["Stěžovatel požaduje i další nemovitosti, které byly uvedeny v",
                                "přiloženém výpisu z pozemkové knihy."]) in v
    assert ("furniture", None, ["1"]) in v and ("furniture", None, ["I. ÚS 57/98"]) in v
    para = next(n for n in nodes if n["kind"] == "paragraph" and raw[n["segments"][0][1]:].startswith("Stěžovatel".encode()))
    assert [n["kind"] for n in nodes if n["parent_key"] == para["node_key"]] == ["furniture", "furniture"]
    assert ("paragraph", None, ["Další odstavec."]) in v
    assert ("paragraph", None, ["I. ÚS 57/98"]) in v            # the title line above the first body line stays


def test_running_head_between_paragraphs_and_cited_case(tmp_path):
    text = ("II. ÚS 179/96\nUSNESENÍ\n" + LONG + "Návrh se odmítá.\nOdůvodnění:\n"
            "Lhůta uplynula dne 15. 7. 1996.\n2\nII. ÚS 179/96\nDne 18.7.1996 obdržel Ústavní soud sdělení.\n"
            "Ústavní soud odkazuje na usnesení sp. zn.\nII. ÚS 179/96\nve věci samé.\n")
    raw, nodes = build(tmp_path, "cz-us", text, "II.ÚS 179/96")
    v = view(raw, nodes)
    assert ("paragraph", None, ["Lhůta uplynula dne 15. 7. 1996."]) in v
    assert ("furniture", None, ["II. ÚS 179/96"]) in v
    assert ("paragraph", None, ["Dne 18.7.1996 obdržel Ústavní soud sdělení."]) in v
    assert ("paragraph", None, ["Ústavní soud odkazuje na usnesení sp. zn.\nII. ÚS 179/96\nve věci samé."]) in v


def test_brief_reasons_caption_on_two_lines(tmp_path):
    text = ("30 Cdo 464/2016\nU S N E S E N Í\n" + LONG + "I. Dovolání žalované se odmítá.\n"
            "II. Žádný z účastníků nemá právo na náhradu nákladů dovolacího řízení.\n"
            "Stručné odůvodnění\n(§ 243f odst. 3 o.s.ř.):\nMěstský soud v Praze rozsudkem ze dne 5. listopadu 2013 "
            "žalobu zamítl.\n")
    raw, nodes = build(tmp_path, "cz-ns", text)
    secs = {n["node_key"]: n["kind"] for n in nodes}
    v = [(secs[n["parent_key"]], n["kind"], raw[n["segments"][0][1]:n["segments"][0][2]].decode()) for n in nodes
         if n["kind"] in ("paragraph", "heading")]
    assert ("reasoning", "heading", "Stručné odůvodnění\n(§ 243f odst. 3 o.s.ř.):") in v
    assert ("reasoning", "paragraph", "Městský soud v Praze rozsudkem ze dne 5. listopadu 2013 žalobu zamítl.") in v


def test_brief_reasons_caption_one_line(tmp_path):
    text = ("21 Cdo 2991/2014\nU S N E S E N Í\n" + LONG + "Dovolání povinného se odmítá.\n"
            "Stručné odůvodnění (§ 243f odst. 3 o. s. ř.):\nNejvyšší soud dovolání odmítl.\n")
    raw, nodes = build(tmp_path, "cz-ns", text)
    assert "reasoning" in {n["kind"] for n in nodes}


def test_brief_reasons_caption_with_podle(tmp_path):
    text = ("21 Cdo 2991/2014\nU S N E S E N Í\n" + LONG + "Dovolání povinného se odmítá.\n"
            "Stručné odůvodnění\npodle § 243c odst. 2 o.s.ř.:\nNejvyšší soud dovolání odmítl.\n")
    raw, nodes = build(tmp_path, "cz-ns", text)
    heads = [raw[n["segments"][0][1]:n["segments"][0][2]].decode() for n in nodes if n["kind"] == "heading"]
    assert "Stručné odůvodnění\npodle § 243c odst. 2 o.s.ř.:" in heads


def test_run_in_operative_points(tmp_path):
    text = ("I. ÚS 3440/22\nUSNESENÍ\n" + LONG + "I. Ústavní stížnosti vedené pod sp. zn. I. ÚS 3440/22 a I. ÚS 35/23 "
            "se spojují. II. Ústavní stížnosti se odmítají.III. Náhrada nákladů se nepřiznává.\nOdůvodnění:\nText.\n")
    raw, nodes = build(tmp_path, "cz-us", text)
    v = [x for x in view(raw, nodes) if x[1]]
    assert [x[1] for x in v] == ["I.", "II.", "III."]
    assert v[0][2] == ["I. Ústavní stížnosti vedené pod sp. zn. I. ÚS 3440/22 a I. ÚS 35/23 se spojují."]


def test_lines_going_on_a_sentence(tmp_path):
    text = ("29 Cdo 100/2010\nU S N E S E N Í\n" + LONG + "Dovolání se odmítá.\nOdůvodnění:\n"
            "Dovolatel vyvozuje přípustnost dovolání z ustanovení\n§ 237 odst. 1 písm. c) o. s. ř.\n"
            "Shodně (srov. nález sp. zn.\nIII. ÚS 224/98\n, Sbírka rozhodnutí, svazek 15).\n"
            "§ 2 zákona platí.\n")
    raw, nodes = build(tmp_path, "cz-ns", text)
    v = view(raw, nodes)
    assert ("paragraph", None, ["Dovolatel vyvozuje přípustnost dovolání z ustanovení\n§ 237 odst. 1 písm. c) o. s. ř."]) in v
    assert ("paragraph", None, ["Shodně (srov. nález sp. zn.\nIII. ÚS 224/98\n, Sbírka rozhodnutí, svazek 15)."]) in v
    assert any(x[2] == ["§ 2 zákona platí."] for x in v)      # after a stop a section sign still opens a paragraph


def test_letter_spaced_cues_without_colon(tmp_path):
    text = ("I. ÚS 12/95\nUSNESENÍ\nÚstavní soud ČR rozhodl o návrhu A. Š. proti rozhodnutí Okresního soudu v Praze "
            "ze dne 1. 2. 1995, čj. 13 Co 4/95,\n  t a k t o\nNávrh se o d m í t á.\n   O d ů v o d n ě n í .\n"
            "Navrhovatel se domáhal zrušení rozhodnutí.\n")
    raw, nodes = build(tmp_path, "cz-us", text)
    secs = {n["node_key"]: n["kind"] for n in nodes}
    v = [(secs[n["parent_key"]], raw[n["segments"][0][1]:n["segments"][0][2]].decode()) for n in nodes
         if n["kind"] == "paragraph"]
    assert ("operative_part", "Návrh se o d m í t á.") in v
    assert ("reasoning", "Navrhovatel se domáhal zrušení rozhodnutí.") in v
    raw, nodes = build(tmp_path, "cz-us", text.replace("  t a k t o\n", "postupoval takto\n"))
    assert "operative_part" not in {n["kind"] for n in nodes}     # the plain word without a colon opens nothing


def test_operative_part_without_cue(tmp_path):
    intro = ("Ústavního soudu - senátu složeného z předsedy senátu Josefa Fialy a soudců - ve věci ústavní stížnosti "
             "stěžovatelky proti usnesení Krajského soudu v Brně, za účasti Krajského soudu v Brně jako účastníka řízení.\n")
    for op, head in ((" I. Usnesení Krajského soudu v Brně se ruší.\n", None), (" VýrokÚstavní stížnost se odmítá.\n", "Výrok")):
        raw, nodes = build(tmp_path, "cz-us", "Nález\n" + intro + op + " Odůvodnění\nStěžovatelka podala stížnost.\n")
        secs = {n["node_key"]: n["kind"] for n in nodes}
        v = [(secs[n["parent_key"]], n["kind"], raw[n["segments"][0][1]:n["segments"][0][2]].decode()) for n in nodes
             if n["kind"] in ("paragraph", "heading")]
        assert ("header", "paragraph", intro.strip()) in v
        assert ("operative_part", "paragraph", op.strip()[len(head or ""):]) in v
        assert (head is None) or ("operative_part", "heading", head) in v


def test_wrapped_intro_is_not_split(tmp_path):
    text = ("Nález\nÚstavního soudu - I. senátu složeného z předsedkyně senátu Ivany Janů a soudců Vojena Güttlera - ze dne "
            "12. července 2005\nsp. zn. I. ÚS 305/03 ve věci ústavní stížnosti Ing. P. P. proti rozsudku.\n"
            "Odůvodnění\nStěžovatel podal stížnost.\n")
    raw, nodes = build(tmp_path, "cz-us", text)
    assert "operative_part" not in {n["kind"] for n in nodes}
