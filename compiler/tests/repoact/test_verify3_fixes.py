"""Fixes from the B1 verification at b8401c3: one synthetic text per failing line form, with the
node kinds and byte spans checked against the bytes the rule names."""
from compiler.frontends.repoact import adapter
from compiler.tests.repoact.test_repoact import rec, bundle, all_pass


def nodes(text, name="t"):
    data = text.encode("utf-8")
    b, [(tid, st)] = bundle([(rec(name), data)])
    all_pass(b)
    A = adapter.as_text(data)
    out = []
    for n in b.rows("node"):
        if n["kind"] in ("provision", "furniture", "note", "unparsed"):
            s0, e0 = n["segments"][0][1], n["segments"][0][2]
            out.append((n["kind"], A[s0:e0].decode("utf-8"), n))
    return out, st


def kind(out, k):
    return [t for kk, t, _ in out if kk == k]


def test_es_dotword_article_splits():
    t = ("# Ordenanza\n\n" + "".join(
        f"Artículo {i}. Objeto {i}.\nTexto del artículo {i} que regula la materia.\n\n" for i in range(1, 4))
        + "Artículo. 4. Competencia y procedimiento.\nTexto del artículo cuatro.\n")
    out, st = nodes(t)
    p = kind(out, "provision")
    assert st["provisions"] == 4
    assert p[-1].startswith("Artículo. 4.") and "Artículo. 4." not in p[-2]


def test_tr_gecici_madde_is_its_own_provision():
    t = ("YÖNETMELİK\nÖrnek Yönetmeliği\nAmaç\nMADDE 1 – (1) Amaç örnektir.\n"
         "Yürürlükten\nkaldırılan yönetmelik\nMADDE 2 – (1) Eski yönetmelik kaldırılmıştır.\n"
         "Uygulamaya\ngeçiş durumu\nGEÇİCİ\nMADDE 1 – (1) Belgeler geçerlidir.\n"
         "Yürürlük\nMADDE 3 – (1) Yayımı tarihinde yürürlüğe girer.\n")
    out, st = nodes(t)
    p = kind(out, "provision")
    assert st["provisions"] == 4
    g = [n for k, _, n in out if k == "provision" and n["ext"]["path"][0].startswith("gec:")]
    assert len(g) == 1
    assert "eski yönetmelik kaldırılmıştır" in p[1].lower() and "GEÇİCİ" not in p[1]


def test_numbered_bare_sections_after_enacting_formula():
    body = "".join(f"{i} {w} \n({i % 3 + 1}) Words of section {i} that apply here.\n\n"
                   for i, w in enumerate(["Title", "Commencement", "Interpretation", "Fees"], 1))
    t = ("# Example Order 2020\n\nThe Department makes the following Order:\n\n" + body
         + "2019 Regulation 7\n")
    out, st = nodes(t)
    assert st["provisions"] == 4
    assert all("2019 Regulation 7" not in x.split("\n")[0] for x in kind(out, "provision"))


def test_history_tail_is_notes_not_provision():
    t = ("# 922 KAR 2:230\n\nSection 1. Definitions. Words.\n\nSection 2. Scope. More words here.\n\n"
         "History\n\nHISTORY:\n\n(30 Ky.R. 100; eff. 1-1-2004.)\n\nAddendum\n\nForms (Trailing Info)\n")
    out, st = nodes(t)
    assert st["provisions"] == 2 and st["notes"] == 3
    assert "HISTORY" not in kind(out, "provision")[-1]
    assert kind(out, "note")[0].startswith("History")


def test_cited_body_line_is_text_not_publisher_line():
    t = ("# 02.32.070 Reservation authority\n\nThe council may reserve and dedicate land for public use"
         " by resolution. (Ord. 3646 § 1, 1995; Ord. 3317 § 1, 1990)\n\n---\n")
    out, st = nodes(t)
    assert st["provisions"] == 1
    assert "council may reserve" in kind(out, "provision")[0]


def test_ocr_garble_span_is_unparsed_with_reason():
    gr = "".join(f"Άρθρο {w}\nΚείμενο του άρθρου που ορίζει τους όρους της συμφωνίας ανάμεσα στα μέρη.\n"
                 for w in ("πρώτο",))
    gr = gr * 1 + "Ελληνικό κείμενο του νόμου με πολλά ελληνικά γράμματα. " * 6 + "\n"
    garble = "".join(f"Tric; Ku(3ipvriaric; rric; EMriv1K11c; Aµuvoc; {i}\n" for i in range(12))
    t = "# ΝΟΜΟΣ 1\n\n" + gr + "\x0c" + garble + "\x0cΆρθρο δεύτερο\nΈναρξη ισχύος του νόμου από τη δημοσίευση.\n"
    out, st = nodes(t)
    assert st["provisions"] == 2 and st["unparsed"] == 1
    [(_, u, n)] = [x for x in out if x[0] == "unparsed"]
    assert "Ku(3ipvriaric;" in u and "Άρθρο" not in u
    assert n["ext"]["reason"] == "ocr_garble_latin_lookalike"



ES_BODY = "# Ordenanza\n\n" + "".join(
    f"Artículo {i}. Objeto {i}.\nTexto del artículo {i} que regula la materia.\n\n" for i in range(1, 3))


def _in_bounds(out, t):
    n = len(adapter.as_text(t.encode("utf-8")))
    return all(0 <= r["segments"][0][1] <= r["segments"][0][2] <= n for _, _, r in out)


def test_final_line_heading_without_newline_is_in_bounds():
    # Decreto 2022/61460 (São Paulo) form: the file ends in a heading line with no newline after it.
    t = ES_BODY + "Artículo. 3. Disposición final"
    out, st = nodes(t)
    assert st["provisions"] == 3 and _in_bounds(out, t)


def test_final_line_adjacent_in_bounds_negative():
    t = ES_BODY + "Artículo. 3. Disposición final\n"
    out, st = nodes(t)
    assert st["provisions"] == 3 and _in_bounds(out, t)


def test_amendment_footnote_sentence_is_not_a_bare_section():
    body = "".join(f"{i} {w} \n({i % 3 + 1}) Words of section {i} that apply here.\n\n"
                   for i, w in enumerate(["Title", "Commencement", "Interpretation", "Fees"], 1))
    t = ("# Example Order 2020\n\nThe Department makes the following Order:\n\n" + body
         + "5 Subsection (1A) was amended by SD2019/0001.\n")
    out, st = nodes(t)
    assert st["provisions"] == 4
    assert not any(x.startswith("5 Subsection") for x in kind(out, "provision"))
