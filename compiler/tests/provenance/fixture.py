"""A key-store stand-in built from REAL node texts (fixtures/real_cases.json, taken from the lint indexes
on 17 Dec 2026 for the cases of both trace audits). It follows SPEC.md v1 where the resolver depends on it:
folder-free addresses, ~b<12 hex of text_sha256> for repeated label paths (v1.3), p: keys minted in address order from serial 1 (SPEC v1.1),
path-free snapshots of label paths + text hashes, alias rows. The act identity here is a test stand-in
(the last folder segment, hashed): K1's derivation (ELI > CELEX > URL > title > text) is K1's code."""
import json
import os
import re

from compiler.ids.canon import digest
from compiler.ids.registry import key_token
from compiler.provenance.model import expression_key, snapshot_key

HERE = os.path.dirname(os.path.abspath(__file__))
RELEASE = "g:" + "0" * 64


def real_nodes():
    d = json.load(open(os.path.join(HERE, "fixtures", "real_cases.json"), encoding="utf-8"))
    return d["nodes"], d["cases"]


def node(nodes, tree, prov_id):
    return next(n for n in nodes if n["tree"] == tree and n["prov_id"] == prov_id)


def _base(frag):
    return re.sub(r"~\d+$", "", frag)


class FixtureSource:
    def __init__(self, nodes, prior=None, layout_new=None, older_snapshots=(), records=()):
        """nodes: held node dicts (tree 'idx-fix' = the corrected copy, anything else = national).
        prior: the FixtureSource of the earlier generation (kept keys); layout_new: {(cc, new prov_id): old prov_id}."""
        self.release = RELEASE
        self.nodes = [dict(n, level="idx-fix" if n["tree"] == "idx-fix" else "national", unit=n["cc"]) for n in nodes]
        nat = [n for n in self.nodes if n["level"] == "national"]
        for n in nat:
            n["expression_key"] = expression_key(n["text"])
            act = n["prov_id"].split("#", 1)[0]
            n["act_ident"] = "h:" + digest("act-head", [n["cc"], act.rsplit("/", 1)[-1]])[:24]
            n["label_path"] = _base(n["prov_id"].split("#", 1)[1])
        seen = {}
        for n in nat:
            seen.setdefault((n["act_ident"], n["label_path"]), []).append(n)
        for group in seen.values():
            for n in group:
                suffix = "" if len(group) == 1 else "~b" + n["text_sha256"][:12]      # SPEC v1.3 (pf-addr/2)
                n["address"] = "leg:%s/%s#%s%s" % (n["cc"], n["act_ident"], n["label_path"], suffix)
        # SPEC 4: a later generation keeps a key by address, then by expression key + label path in the act
        old = prior.registry if prior else {}
        old_by_words = {}
        for n in (prior.nodes if prior else []):
            if n["level"] == "national":
                old_by_words.setdefault((n["act_ident"], n["label_path"], n["expression_key"]), set()).add(n["provision_key"])
        self.registry = {}
        serial = 1 + (len(set(old.values())) if prior else 0)
        for a in sorted({n["address"] for n in nat}, key=lambda s: s.encode("utf-8")):
            n = next(x for x in nat if x["address"] == a)
            if a in old:
                self.registry[a] = old[a]
                continue
            k = old_by_words.get((n["act_ident"], n["label_path"], n["expression_key"]), set())
            if len(k) == 1:
                self.registry[a] = next(iter(k))
                continue
            self.registry[a] = key_token("provision", serial)
            serial += 1
        self.history = {}
        for a, k in list(old.items()) + list(self.registry.items()):
            self.history.setdefault(k, set()).add(a)
        if prior:
            for k, s in prior.history.items():
                self.history.setdefault(k, set()).update(s)
        self.occ = {}
        for n in nat:
            n["provision_key"] = self.registry[n["address"]]
            self.occ.setdefault(n["provision_key"], []).append(
                {k: n[k] for k in ("provision_key", "address", "expression_key", "text_sha256", "level", "unit", "prov_id",
                                   "act_id", "file", "official_url")})
        self.alias_rows = {}
        for n in nat:
            self.alias_rows.setdefault(("lint-prov", "national/%s|%s" % (n["cc"], n["prov_id"])), []).append(n["provision_key"])
            self.alias_rows.setdefault(("lint-prov-bare", "%s|%s" % (n["cc"], n["prov_id"])), []).append(n["provision_key"])
        for (cc, new), old in (layout_new or {}).items():
            pk = [n["provision_key"] for n in nat if n["cc"] == cc and n["prov_id"] == old]
            self.alias_rows.setdefault(("layout-new", "national/%s|%s" % (cc, new)), []).extend(pk)
        self.snaps = {}
        units = {}
        for n in self.nodes:
            units.setdefault((n["level"], n["unit"]), []).append((_base(n["prov_id"].split("#", 1)[1]), n["text_sha256"]))
        for (level, unit), rows in units.items():
            self.snaps[snapshot_key(level, unit, rows)] = dict(level=level, unit=unit, current=True)
        for s, level, unit in older_snapshots:
            self.snaps.setdefault(s, dict(level=level, unit=unit, current=False))
        self.records = list(records)

    def key(self, tree, prov_id):
        return next(n["provision_key"] for n in self.nodes if n["tree"] == tree and n["prov_id"] == prov_id)

    # -- the source interface --------------------------------------------------------------------------
    def occurrences(self, pk):
        return [dict(o) for o in self.occ.get(pk, [])]

    def addresses(self, pk):
        return sorted(self.history.get(pk, ()))

    def text(self, level, unit, prov_id):
        t = [n["text"] for n in self.nodes if n["level"] == level and n["unit"] == unit and n["prov_id"] == prov_id]
        return t[0] if len(t) == 1 else None

    def snapshot_info(self, s):
        return self.snaps.get(s)

    def current_snapshot(self, level, unit):
        return next((s for s, d in self.snaps.items() if d["current"] and (d["level"], d["unit"]) == (level, unit)), None)

    def aliases(self, scheme, value):
        pks = sorted(set(self.alias_rows.get((scheme, value), [])))
        if not pks:
            return []
        if len(pks) == 1:
            return [{"provision_key": pks[0], "status": "resolved", "candidates": []}]
        return [{"provision_key": None, "status": "ambiguous", "candidates": pks}]

    def records_by_id(self, i):
        return [r for r in self.records if (r.get("artefact") or {}).get("id") == i]

    def quote_places(self, k):
        return [p for r in self.records for p in r["places"] if p.get("quote_key") == k]
