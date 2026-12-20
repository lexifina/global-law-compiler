"""FLAG-10189: the provision's own words after the heading line carry a role mark."""
from compiler.frontends.ee_git.run_bundle import build


def test_provision_closing_role():
    files = [("ps/para-001.md", "# § 1. Pealkiri\n\nEesti on iseseisev.\n".encode())]
    b, _ = build(files, "test")
    prov = [n for n in b.rows("node") if n["kind"] == "provision"][0]
    segs = prov.get("segments") or []
    assert any(len(s) > 3 and s[3] == "closing" for s in segs), segs


def test_roles_check_passes():
    import glcv.checks as C
    files = [("ps/para-001.md", "# § 1. Pealkiri\n\nEesti on iseseisev.\n".encode()),
             ("ps/para-002.md", "# § 2. Teine\n".encode())]
    b, _ = build(files, "test")
    res = C.run_all(b)
    res = res[0] if isinstance(res, tuple) else res
    r = [x for x in res if x["check"] == "C02_roles"][0]
    assert r["ok"], r["examples"][:3]
