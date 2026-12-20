# detector-id: refs engine: 6d35a6181f9246b2e363139efb373cac4e68733c
# From our linting engine, citations.py. It needs the rest of the engine to run.
"""Citations: parse each provision with the country's grammar pack and resolve against the index
-> index/<cc>/citations.parquet (SPEC.md). Resolution: resolved | self | not_held | not_found_in_act | ambiguous | eu |
regional | external. not_held (the cited act is not in the index) is a coverage gap, never a fault."""
from __future__ import annotations

import re
from collections import defaultdict

import pyarrow as pa

from lawlint.detectors.common import UNIT_FAMILY, has_sub, label_style, main_key, sha16

CIT_SCHEMA = pa.schema([
    ("cit_id", pa.string()), ("src_prov_id", pa.string()), ("start", pa.int64()), ("end", pa.int64()), ("raw", pa.string()),
    ("target_act_raw", pa.string()), ("target_act_id", pa.string()), ("target_path", pa.list_(pa.string())),
    ("target_prov_id", pa.string()), ("resolution", pa.string()), ("grammar", pa.string())])


AMEND = re.compile(r"(?i)amend|novel|modific|änder|zmen|změn|mění|menia|izmjen|izmen|dopun|измен|допълн|допун|zmian|"
                   r"wijzig|ændr|endring|ändring|muutta|módosít|muudat|grozī|pakeit|τροποπ|ndryshim|spremem")


def norm_num(n) -> str | None:
    if n is None:
        return None
    s = str(n).strip().lower()
    s = re.sub(r"^(?:no|nr|n[°º]|č|br|št|act|cap)[.\-\s]*(?=\d)", "", s)
    s = re.sub(r"(?<=\d)[.\s](?=\d{3}\b)", "", s)          # 1.593 -> 1593
    s = re.sub(r"\s+", "", s)
    s = re.sub(r"^0+(?=\d)", "", s)
    return s or None


def norm_title(t) -> str:
    t = str(t or "").lower()
    t = re.sub(r"\([^)]*\)", " ", t)
    t = re.sub(r"\b(1[6-9]\d\d|20\d\d)\b", " ", t)
    t = re.sub(r"[^\w\s]", " ", t)
    t = re.sub(r"\b(the|of|a|an)\b", " ", t)
    return re.sub(r"\s+", " ", t).strip()


class ActLookup:
    def __init__(self, acts: dict):
        self.acts = acts
        self.by_kny, self.by_ny, self.by_kn, self.by_n, self.by_title, self.by_kind = (defaultdict(list) for _ in range(6))
        for aid, a in acts.items():
            n, y, k = norm_num(a.get("number")), str(a.get("year") or "")[:4] or None, a.get("kind")
            if n and "/" in n and y and n.endswith("/" + y):
                n = n[: -len(y) - 1]
            if n:
                self.by_kny[(k, n, y)].append(aid)
                self.by_ny[(n, y)].append(aid)
                self.by_kn[(k, n)].append(aid)
                self.by_n[n].append(aid)
            t = norm_title(a.get("title"))
            if t:
                self.by_title[(t, y)].append(aid)
                self.by_title[(t, None)].append(aid)
            self.by_kind[k].append(aid)

    def find(self, c) -> tuple[str, list]:
        """('hit', [act_id]) | ('ambiguous', [...]) | ('miss', [])."""
        n, y, k = norm_num(c.act_number), c.act_year, c.act_kind
        if n and "/" in n and not y:
            n, _, y2 = n.partition("/")
            y = y2[:4] if len(y2) >= 4 else ("19" + y2 if len(y2) == 2 and y2.isdecimal() and int(y2) > 30 else "20" + y2 if len(y2) == 2 and y2.isdecimal() else None)
        for cands in ((self.by_kny.get((k, n, y)) if n and y else None), (self.by_ny.get((n, y)) if n and y else None),
                      (self.by_kn.get((k, n)) if n and not y else None)):
            if cands and k and k not in ("other",):
                same = [a for a in cands if self.acts[a].get("kind") in (k, None, "other")]
                if not same:
                    return "ambiguous", cands          # 'zákon č. 118/1945 Sb.' found as a notice of another series
                cands = same
            if cands:
                if c.act_title and len(cands) == 1 and AMEND.search(str(self.acts[cands[0]].get("title") or "")) \
                        and not AMEND.search(c.act_title):
                    return "ambiguous", cands            # the number names an amending act, the title the act it amends
                return ("hit", cands) if len(cands) == 1 else ("ambiguous", cands)
        if c.act_title:
            words = norm_title(c.act_title).split()[:12]
            spans = sorted(((i, j) for i in range(len(words)) for j in range(i + 2, len(words) + 1)),
                           key=lambda ij: (ij[0] - ij[1], ij[0]))     # longest first, then leftmost
            for i, j in spans:
                key = " ".join(words[i:j])
                for yy in ((y, None) if y else (None,)):
                    cands = self.by_title.get((key, yy))
                    if cands:
                        cands = self._current(cands)
                        return ("hit", cands) if len(cands) == 1 else ("ambiguous", cands)
        if k == "constitution" and not n:
            cands = self.by_kind.get("constitution") or []
            if y:
                cands = [a for a in cands if str(self.acts[a].get("year") or "")[:4] == y] or cands
            cands = self._current(cands)
            if cands:
                return ("hit", cands) if len(cands) == 1 else ("ambiguous", cands)
        return "miss", []

    def _current(self, cands):
        live = [a for a in cands if (self.acts[a].get("status") or "unknown") in ("in-force", "unknown")]
        return live if len(live) == 1 else cands


def _sub_state(u, sub) -> str:
    """found | missing | unheld. 'missing' only when the unit holds designations of the cited style at every cited depth
    (the index or the printed designations reach the cited level) and the cited path is printed nowhere in it."""
    if u.amending or not sub:
        return "found"                               # an amending unit: its points are another act's
    if u.tuples and has_sub(u.tuples, tuple(sub)):
        return "found"
    if all(x in u.labs for x in sub) and (len(sub) == 1 or not u.tuples):
        return "found"
    if not u.tuples:
        return "unheld"
    for i, lab in enumerate(sub):
        st = label_style(lab)
        if not any(len(t) > i and label_style(t[i]) == st for t in u.tuples):
            return "unheld"                          # the unit is not held down to this level in this style
    return "missing"


def _sub_found(u, sub) -> bool:
    return _sub_state(u, sub) != "missing"


def resolve(c, src_act_id: str, src_top, structs: dict, lookup: ActLookup, src_family: str | None,
            unprinted=frozenset()):
    """-> dict(resolution, target_act_id, target_prov_id, target_unit, target_path, why). unprinted: levels counted, not
    printed (French alinéas): never checked against designations."""
    out = dict(resolution=None, target_act_id=None, target_prov_id=None, target_unit=None, target_path=None, why=None)
    if c.regional:
        out["resolution"] = c.regional
        return out
    if c.external:
        out["resolution"] = "external"
        return out
    named = bool(c.act_number or c.act_year or c.act_title or c.act_kind) and not c.self_ref
    if named:
        hit, ids = lookup.find(c)
        if hit == "miss":
            out["resolution"] = "not_held"
            return out
        if hit == "ambiguous":
            out["resolution"] = "ambiguous"
            out["why"] = ",".join(ids[:5])
            return out
        tgt = ids[0]
    else:
        tgt = src_act_id
    out["target_act_id"] = tgt
    st = structs.get(tgt)
    if c.top is None and not c.sub:
        out["resolution"] = "self" if tgt == src_act_id else "resolved"
        return out
    if st is None:
        out["resolution"] = "not_held"
        return out
    fam = UNIT_FAMILY.get((c.unit or "").lower())
    if c.top is None:
        # relative to the citing unit: '(2)', 'paragraph (b)'
        if src_top is None:
            out["resolution"] = "ambiguous"
            return out
        out["target_prov_id"] = src_top.prov_id
        out["target_unit"] = src_top
        out["target_path"] = [src_top.label] + list(c.sub)
        s = "found" if set(c.sub_units) & unprinted else _sub_state(src_top, c.sub)
        out["resolution"] = {"found": "self", "missing": "not_found_in_act", "unheld": "ambiguous"}[s]
        out["why"] = {"found": None, "missing": "sub", "unheld": "sub-unheld"}[s]
        return out
    act_fams = {UNIT_FAMILY.get(x) for x in st["codes"]} - {None}
    if not named and fam and act_fams and fam not in act_fams:
        out["resolution"] = "external"          # 'article 12' in an act of sections: another instrument
        out["target_act_id"] = None
        return out
    units = (st["tops"].get((src_top.series, c.top)) if src_top is not None and tgt == src_act_id else None) or \
        st["tops"].get(main_key(st, UNIT_FAMILY.get((c.unit or "").lower()), c.top)) or []
    out["target_path"] = [c.top] + list(c.sub)
    if not units:
        # a separately numbered series (annex) holding it is not this unit
        out["resolution"] = "not_found_in_act"
        out["why"] = "top"
        return out
    live = [u for u in units if not u.inactive]
    u = (live or units)[0]
    out["target_unit"] = u
    out["target_prov_id"] = u.prov_id
    s = "found" if not c.sub or set(c.sub_units) & unprinted else _sub_state(u, c.sub)
    if s != "found":
        out["resolution"] = "not_found_in_act" if s == "missing" else "ambiguous"
        out["why"] = "sub" if s == "missing" else "sub-unheld"
        return out
    out["resolution"] = "self" if tgt == src_act_id else "resolved"
    return out


def cit_row(row, c, res, pack) -> dict:
    return {
        "cit_id": sha16(row["prov_id"], c.start, c.end, c.top, c.sub),
        "src_prov_id": row["prov_id"], "start": c.start, "end": c.end, "raw": c.raw,
        "target_act_raw": c.act_raw, "target_act_id": res["target_act_id"],
        "target_path": [str(x) for x in (res["target_path"] or [])] or None,
        "target_prov_id": res["target_prov_id"], "resolution": res["resolution"],
        "grammar": f"{pack.lang}@{pack.version}",
    }
