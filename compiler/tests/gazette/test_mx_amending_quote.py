"""B1.7 #26 (Mexico DOF 5339161 layout): a decree whose ordinal articles ('Artículo Primero.- ... para quedar
como sigue:') each quote an amended article. The quoted articles ('Artículo 64. ...') are amended text, one quote
node per amending article, not provisions of the decree. Synthetic text; no corpus access."""
from compiler.tests.gazette.test_adapter import bundle, rec, all_pass

TXT = ("---\ntitle: Decreto por el que se reforman diversas leyes\n---\n\n"
       "DECRETO por el que se reforman diversas leyes.\n\nEl Congreso decreta:\n\n"
       "Artículo Primero.- Se reforma la fracción II del artículo 64 de la Ley A, para quedar como sigue:\n\n"
       "Artículo 64. ...\n  I. ...\n  II. Texto nuevo de la fracción.\n\n"
       "Artículo Segundo.- Se reforma el artículo 28 de la Ley B, para quedar como sigue:\n\n"
       "Artículo 28.- Las mujeres disfrutarán de un descanso.\n\n"
       "Artículo 29.- Texto nuevo del artículo siguiente.\n\n"
       "Artículo Tercero.- Se deroga el artículo 5 de la Ley C.\n\n"
       "TRANSITORIOS\n\nPRIMERO. El presente Decreto entrará en vigor al día siguiente.\n\n"
       "SEGUNDO. Se derogan las disposiciones que se opongan.\n\n"
       "México, D.F., a 20 de febrero de 2014.- Sen. Uno, Presidente.- Rúbrica.\n")


def _tree(t):
    data = t.encode()
    b, [(tid, st)] = bundle([(rec("2014/5339161", unit="2:mexico-dof-sidof-r2-regulations-wave5",
                                  path="acts/decree/2014/5339161.md"), data)])
    nodes = list(b.rows("node"))
    txt = lambda n: data[n["segments"][0][1]:n["segments"][0][2]].decode()
    return b, st, nodes, txt


def test_quoted_articles_are_quotes():
    b, st, nodes, txt = _tree(TXT)
    prov = [txt(n).split("\n")[0] for n in nodes if n["kind"] == "provision"]
    assert not any(p.startswith(("Artículo 64", "Artículo 28", "Artículo 29")) for p in prov), prov
    assert sum(p.startswith("Artículo ") for p in prov) == 3 and st["provisions"] == 5, prov
    q = [n for n in nodes if n["kind"] == "quote"]
    assert len(q) == 2 and st["quotes"] == 2
    assert txt(q[0]).startswith("Artículo 64.") and txt(q[0]).rstrip().endswith("fracción.")
    assert txt(q[1]).startswith("Artículo 28.-") and txt(q[1]).rstrip().endswith("artículo siguiente.")
    assert all(n["ext"]["role"] == "amended_text" for n in q)
    assert [n for n in nodes if n["kind"] == "signature"]
    all_pass(b)


def test_without_como_sigue_articles_stay():
    t = TXT.replace("para quedar como sigue:", "en vigor.")
    b, st, nodes, txt = _tree(t)
    assert not [n for n in nodes if n["kind"] == "quote"]
    prov = [txt(n).split("\n")[0] for n in nodes if n["kind"] == "provision"]
    assert any(p.startswith("Artículo 64") for p in prov)
    all_pass(b)


def test_como_sigue_with_full_stop():
    # 5339161 'Artículo Tercero ... para quedar como sigue.' ends with a full stop instead of a colon
    t = TXT.replace("Ley B, para quedar como sigue:", "Ley B, para quedar como sigue.")
    b, st, nodes, txt = _tree(t)
    assert len([n for n in nodes if n["kind"] == "quote"]) == 2 and st["provisions"] == 5
    all_pass(b)


ENACT = ("---\ntitle: Decreto por el que se expide la Ley A\n---\n\n"
         "DECRETO por el que se expide la Ley A y se reforma la Ley B.\n\nEl Congreso decreta:\n\n"
         "Artículo Primero.- Se expide la Ley A, para quedar como sigue:\n\n"
         "Artículo 1. La presente Ley es de orden público.\n\n"
         "Artículo 2. Para los efectos de esta Ley se entiende por dependencias las secretarías.\n\n"
         "Artículo Segundo.- Se reforma el artículo 12 de la Ley B, para quedar como sigue:\n\n"
         "Artículo 12. Texto nuevo del artículo.\n\n"
         "TRANSITORIOS\n\nPRIMERO. El presente Decreto entrará en vigor al día siguiente.\n\n"
         "México, D.F., a 20 de febrero de 2025.- Sen. Uno, Presidente.- Rúbrica.\n")


def test_enacted_law_articles_stay_provisions():
    # 'Se expide la Ley ..., para quedar como sigue:' enacts a new law: its articles are provisions of the
    # instrument; the reform article after it still quotes its amended text
    b, st, nodes, txt = _tree(ENACT)
    prov = [txt(n).split("\n")[0] for n in nodes if n["kind"] == "provision"]
    assert any(p.startswith("Artículo 1.") for p in prov) and any(p.startswith("Artículo 2.") for p in prov), prov
    assert not any(p.startswith("Artículo 12.") for p in prov), prov
    q = [n for n in nodes if n["kind"] == "quote"]
    assert len(q) == 1 and txt(q[0]).startswith("Artículo 12.")
    all_pass(b)
