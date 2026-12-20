"""Fix from verify4 at d475ec4 (Brno statute 20/2001): a body part heading printed just above the
first article repeats a contents line printed before the first contents entry, and a part heading
printed mid-line after a sentence end opens that part."""
from compiler.frontends.repoact import adapter, passes
from compiler.tests.repoact.test_verify3_fixes import nodes, kind

TITLES = {1: "ÚZEMÍ", 2: "OBČANÉ", 3: "ZASTUPITELSTVO", 4: "RADA", 5: "PRIMÁTOR", 6: "VÝBORY"}


def cz(mid="Toto je věta. ČÁST II. ORGÁNY MĚSTA A MĚSTSKÝCH ČÁSTÍ"):
    toc = ("OBSAH STRANA\n\nČÁST I. ÚZEMÍ MĚSTA A OBČANÉ MĚSTA\n\n"
           + "".join(f"Čl. {i} {TITLES[i].title()} města ........................ {i}\n\n" for i in range(1, 3))
           + "ČÁST II. ORGÁNY MĚSTA A MĚSTSKÝCH ČÁSTÍ\n\n"
           + "".join(f"Čl. {i} {TITLES[i].title()} města ........................ {i}\n\n" for i in range(3, 7)))
    body = "ČÁST I. ÚZEMÍ MĚSTA A OBČANÉ MĚSTA\n\n"
    for i in range(1, 7):
        body += f"ČLÁNEK {i} - {TITLES[i]} MĚSTA\n\n[1] Text článku {i} o působnosti města a jeho orgánů.\n\n"
        if i == 2:
            body += f"[2] Občané města mají práva podle zákona. {mid}\n\n"
    return "# Statut města\n\n" + toc + body


def _ctx(text):
    lines, seps, fm, front, chunks, whole, used = adapter.layout(text, detail=True)
    return lines, {c["path"][0]: (c["context"], c) for c in chunks if c["path"]}


def test_cz_body_part_heading_leaves_contents():
    lines, ch = _ctx(cz())
    f = ch["furn:contents"][1]
    body_part = max(i for i, ln in enumerate(lines) if ln.startswith("ČÁST I."))
    assert f["b"] <= body_part, (f["b"], body_part)


def test_cz_midline_part_opens_part():
    lines, ch = _ctx(cz())
    assert ch["art:1"][0] == ["part:i"] and ch["art:2"][0] == ["part:i"]
    assert ch["art:3"][0] == ["part:ii"] and ch["art:6"][0] == ["part:ii"]
    out, st = nodes(cz(), name="t.md")
    p = kind(out, "provision")
    a2 = [t for t in p if t.startswith("ČLÁNEK 2")][0]
    assert a2.rstrip().endswith("Toto je věta.") and "ČÁST II" not in a2
    from compiler.tests.repoact.test_verify3_fixes import bundle, rec, all_pass
    data = cz().encode("utf-8")
    b, _ = bundle([(rec("t.md"), data)])
    heads = [data[n["segments"][0][1]:n["segments"][0][2]].decode("utf-8") for n in b.rows("node") if n["kind"] == "heading"]
    assert "ČÁST II. ORGÁNY MĚSTA A MĚSTSKÝCH ČÁSTÍ" in heads, heads


def test_cz_lowercase_part_reference_negative():
    # adjacent negative: a lower-case reference "části II." mid-line is text, the part does not change
    lines, ch = _ctx(cz(mid="Podrobnosti stanoví části II. Statutu."))
    assert ch["art:3"][0] == ["part:i"] and ch["art:6"][0] == ["part:i"]


def test_cz_midline_part_needs_sentence_end_negative():
    # adjacent negative: "ČÁST II." mid-line not after a sentence end (a cited title) stays text
    lines, ch = _ctx(cz(mid="podle ustanovení ČÁST II. ORGÁNY MĚSTA"))
    assert ch["art:3"][0] == ["part:i"]
