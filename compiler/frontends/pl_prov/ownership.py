"""Tax ownership guard for the Polish corpus (decision E: the P7 map controls tax acts).

The P7 map v3 (sha256 below) lists 28 Polish tax-effort trees, all with status
"unmatched" and tree_kind whole_act or similar: unmatched is not cleared. Each row was
compared by hand with the held corpus at the commit (title, ELI number, consolidated
text line, folder). Act folders that hold the same act as a tax-effort tree are routed
"held": listed in the manifest, never parsed here (the tax effort's trees are the
profile). Act folders of tax acts whose text is not held (metadata only) are not in
this list: they hold no provision files. A match by title only is held pending a
decision for a person.
"""
from __future__ import annotations

MAP_SHA256 = "8900bc9bc28ff02f851d7b1b2814a117eb696a1fc2476f039ed027739cc15b7a"

# act folder -> (match kind, P7 rows, note)
HELD = {
    "rozporzadzenie/2024/1362": ("eli_exact", ["du2024_1362_minimalne"], "DU 2024/1362"),
    "ustawa/2024/1915": ("eli_exact", ["du2024_1915_swiadczenia_zm"], "DU 2024/1915"),
    "ustawa/1991/350": ("tekst_jednolity", ["pit_tj2025", "pit_tj2026_592"], "PIT, consolidated DU 2026/592"),
    "ustawa/1992/86": ("tekst_jednolity", ["cit_tj2026_554"], "CIT, consolidated DU 2026/554"),
    "ustawa/2004/535": ("tekst_jednolity", ["pl_vat_tj2026_1263_eli_20261212"], "VAT, consolidated DU 2026/1263"),
    "rozporzadzenie/2024/1055": ("folder_only", ["mp2024_1055_ikze"], "number only; P7 row is MP 2024/1055"),
    "rozporzadzenie/2024/1084": ("folder_only", ["mp2024_1084_zdrowotna_liniowy"], "number only; P7 row is MP 2024/1084"),
    "ustawa/1998/887": ("title", ["sus_tj2025", "sus_tj2026_1474"], "social insurance system act"),
    "ustawa/1997/926": ("title", [], "tax ordinance; not in the map; decision for a person"),
}


def default_guard(path: str, data: bytes):
    """(route, info) for one provision file; route "held" for the folders above."""
    act = "/".join(path.split("/")[:3])
    if act in HELD:
        kind, rows, note = HELD[act]
        return "held", {"match": kind, "p7_rows": rows, "note": note, "map_sha256": MAP_SHA256}
    return "emit", None


default_guard.map_sha256 = MAP_SHA256
default_guard.signed_off_by = None
