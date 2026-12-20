"""Mexican decree with a sole article ('Artículo Único') amending another law: the amended text it quotes is one
quote node, not provisions; the transitional articles are a division of their own; the printed operative count is 1
(synthetic copy shaped like a held DOF decree)."""
from compiler.tests.gazette.test_adapter import bundle, rec, all_pass, adapter   # noqa: F401

MX = ("---\ntitle: Decreto por el que se adiciona una fracción X Bis al artículo 34 de la Ley General.\n"
      "kind: decree\nlanguage: es\n---\n"
      "DECRETO por el que se adiciona una fracción X Bis al artículo 34 de la Ley General.\n"
      "  \"EL CONGRESO GENERAL DE LOS ESTADOS UNIDOS MEXICANOS, DECRETA:\n"
      "  Artículo Único.- Se adiciona una fracción X Bis al artículo 34 de la Ley General, para quedar como sigue:\n"
      "  Artículo 34.- ...\n  I. a X. ...\n  X Bis. Diseñar políticas y programas;\n  XI. a XIII. ...\n"
      "  Transitorios\n \n"
      "  Primero.- El presente Decreto entrará en vigor el día siguiente al de su publicación.\n"
      "  Segundo.- Las obligaciones se sujetarán a la disponibilidad presupuestaria.\n"
      "  Ciudad de México, a 13 de septiembre de 2022.- Sen. A, Presidente.- Dip. B, Presidente.\n").encode()


def test_sole_article_quotes_amended_text_and_counts_one():
    b, [(tid, st)] = bundle([(rec("mx", unit="2:mx-dof"), MX)])
    nodes = b.rows("node")
    prov = [n for n in nodes if n["kind"] == "provision"]
    trans = [p for p in prov if p["ext"]["path"][:1] == ["trans"]]
    oper = [p for p in prov if p["ext"]["path"][:1] != ["trans"]]
    assert len(oper) == 1 and len(trans) == 2
    q = [n for n in nodes if n["kind"] == "quote"]
    assert len(q) == 1 and q[0]["ext"]["role"] == "amended_text"
    assert not any("34" == (p.get("label_raw") or "").split()[-1].rstrip(".-") for p in prov)
    assert any(n["kind"] == "division" and n.get("ext", {}).get("role") == "transitional" for n in nodes)
    assert any(n["kind"] == "signature" for n in nodes)
    assert st["printed"]["stated"] == 1 and st["printed"]["got"] == 1
    all_pass(b)


def test_sole_article_not_first_is_not_sole():
    t = MX.replace("Artículo Único.-".encode(), "Artículo 1.-".encode())
    b, [(tid, st)] = bundle([(rec("mx2", unit="2:mx-dof"), t)])
    assert "printed" not in st or st["printed"] is None
    all_pass(b)
