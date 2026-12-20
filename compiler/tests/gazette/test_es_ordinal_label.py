"""Spanish ordinal article lines 'Artículo primero.- Las ...' (CL DO 2820099) and 'ARTICULO UNICO.- Se' (MX DOF
4788322): the label is the designation up to '.-'; the words after it belong to the provision text (B1.7)."""
from compiler.tests.gazette.test_adapter import bundle, rec, all_pass   # noqa: F401


def _labs(t, rid, unit):
    A = t.encode()
    b, [(tid, st)] = bundle([(rec(rid, unit=unit), A)])
    all_pass(b)
    pr = [n for n in b.rows("node") if n["kind"] == "provision"]
    return A, pr


def test_cl_ordinal_label_stops_at_dot_dash():
    t = ("LEY NÚM. 1\n\nArtículo 1.- Las normas de esta ley rigen.\n\nArtículo 2.- La ley se aplica.\n\n"
         "Disposiciones transitorias\n\n"
         "Artículo primero.- Las asociaciones deportivas que actualmente se\nencuentren en actividad.\n\n"
         "Artículo segundo.- Las federaciones deportivas a las que se refiere el artículo 2.\n")
    A, pr = _labs(t, "acts/9000001", "cl-diario-oficial-national-20260101-20260831")
    labs = [p.get("label_raw") for p in pr]
    assert "Artículo primero." in labs and "Artículo segundo." in labs, labs
    for p in pr:
        if p.get("label_raw") == "Artículo primero.":
            s, e = p["segments"][-1][1], p["segments"][-1][2]
            assert "Las asociaciones" in A[s:e].decode() and "en actividad." in A[s:e].decode()


def test_mx_sole_article_label():
    t = ("DECRETO por el que se modifica el diverso.\n\nAl margen un sello.\n\n"
         "DECRETA:\n\nARTICULO UNICO.- Se\nmodifica el artículo primero del decreto presidencial.\n\n"
         "TRANSITORIO\n\nUNICO.- El presente Decreto entrará en vigor al día siguiente.\n")
    A, pr = _labs(t, "acts/decree/1988/9000002", "mx-dof-sidof-r2-regulations-wave9")
    labs = [p.get("label_raw") for p in pr]
    assert "ARTICULO UNICO." in labs, labs
    assert not any("Se" == (l or "").split()[-1] for l in labs)
