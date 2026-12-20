"""Pre-emit routing of tax act folders (version ownership), injectable into run_bundle.build.

A guard maps (path, bytes) to one route before any parsing:
  emit        the file is parsed by adapter.emit;
  profile     the same version is already held as a tax-effort tree: not parsed here, the
              tree comes from the profile (upstream_file names it);
  quarantine  ownership is uncertain: not parsed, kept as evidence with the reason;
  held        no verified partition covers the folder: not parsed, kept as evidence.
Routes are disjoint and every input file gets exactly one.

Default (no verified partition): folders in versions.TAX are held, all others emit.
With a partition (the P7 ownership map, pinned by sha256 and named by its sign-off), a file
of a tax folder is routed by the map rows of its act, whole-act evidence first:
  0. the folder's PIN version (akt id in its README) must be a real id, else quarantine;
  1. whole-act rows: every row needs real non-empty version ids; a row that contradicts the PIN
     (same_version at another id, other_version naming the PIN id or judged against another
     index version) -> quarantine; a same_version row at the PIN id -> profile (even when
     excerpt rows exist: an excerpt's format cannot override whole-act coverage);
  2. excerpt rows naming this exact file (ee_<act>_para-<n>[_vYYYY]_gl_<date>):
     a. an upstream excerpt whose source sha256 equals the file's bytes -> profile;
     b. all same_version, no year variant, akt id of official_url = PIN id -> profile, but
        quarantine when every upstream sha is known and none is equal (contested);
     c. every excerpt row other_version naming a real akt id that equals its official_url akt id,
        differs from the PIN, agrees with any index id (= PIN) and its version ids, and no unknown
        whole row -> emit (distinct history);
     d. anything else -> quarantine. Differing bytes alone never prove another legal version;
  3. only other_version whole rows -> emit (distinct history); unknown relation -> quarantine;
  4. no row for the act -> emit (no upstream tree).
A folder of versions.TAX with no row at all in the map is quarantined (map gap).

Authority (decision E, review ruling on FLAG-10148, 15 Dec 20:55Z): for tax acts (versions.TAX)
the signed P7 map is authoritative for versions and ownership and this guard defers to it; for every
other act the central dispatcher is authoritative: a non-tax file always routes emit
(authority central_dispatcher) and map rows naming a non-tax act are ignored and listed in gaps."""
from __future__ import annotations

import hashlib
import json
import os
import re

from . import versions as V

EXCERPT = re.compile(r"^ee_([a-z]+)_para-([0-9]+(?:b[0-9]+)?)(_v\d{4})?_gl_\d{8}$")
AKT = re.compile(r"riigiteataja\.ee/akt/(\d{9,})")
REAL = re.compile(r"^\d{9,}$")
OTHER = re.compile(r"^other_version(?::(\d+))?(?:\s*\(index (\d+)\))?$")


def default_guard(path, data=None):
    act = V.act_of(path)
    if act in V.TAX:
        return "held", {"reason": "ownership_partition_unverified", "act": act}
    return "emit", {}


class Partition:
    """Routing from a pinned ownership map; pin_versions: act folder -> akt id at the PIN."""

    def __init__(self, rows, pin_versions, map_sha256, signed_off_by, upstream_sha=None):
        if not signed_off_by:
            raise ValueError("a partition needs the reference of its sign-off")
        self.map_sha256, self.signed_off_by = map_sha256, signed_off_by
        self.pin_versions = dict(pin_versions)
        self.upstream_sha = dict(upstream_sha or {})     # upstream_file -> source sha256 of its tree
        self.by_file, self.whole, self.gaps = {}, {}, []
        for r in rows:
            if r.get("index_unit") != "ee" and r.get("upstream_cc") != "EE":
                continue
            ia = r.get("index_act_id") or ""
            if not ia.startswith("seadused/"):
                self.gaps.append({"act": r.get("act"), "reason": "no index act", "status": r.get("status")})
                continue
            act = ia.split("/", 1)[1]
            if act not in V.TAX:
                self.gaps.append({"act": r.get("act"), "reason": "non-tax act: central dispatcher authoritative"})
                continue
            m = EXCERPT.match(r.get("act") or "")
            if r.get("tree_kind") == "excerpt" and m and m.group(1) == act:
                n, _, b = m.group(2).partition("b")
                f = "seadused/%s/para-%s%s.md" % (act, n.zfill(3), "b" + b if b else "")
                self.by_file.setdefault(f, []).append((r, m.group(3)))
            elif r.get("tree_kind") == "excerpt":
                self.gaps.append({"act": r.get("act"), "reason": "excerpt name not resolvable"})
            else:
                self.whole.setdefault(act, []).append(r)
        self.excerpt_acts = {f.split("/")[1] for f in self.by_file}   # acts with excerpt rows, built once

    @classmethod
    def load(cls, map_path, expected_sha256, pin_versions, signed_off_by, upstream_sha=None):
        with open(map_path, "rb") as fh:
            raw = fh.read()
        got = hashlib.sha256(raw).hexdigest()
        if got != expected_sha256:
            raise ValueError("ownership map sha256 %s, expected %s" % (got, expected_sha256))
        rows = [json.loads(l) for l in raw.decode("utf-8").splitlines() if l.strip()]
        return cls(rows, pin_versions, got, signed_off_by, upstream_sha)

    def _whole_status(self, r, pin):
        """('cover'|'other'|'contra'|'unknown', note) of one whole-act row against the PIN version."""
        vids = [str(v.get("version_id") or "") for v in r.get("versions") or []]
        rel = str(r.get("version_relation") or "")
        if not vids or not all(REAL.match(v) for v in vids):
            return "unknown", "missing or unreal version id"
        m = OTHER.match(rel)
        if rel == "same_version":
            return ("cover", "") if pin in vids else ("contra", "same_version at %s, PIN %s" % (",".join(vids), pin))
        if m:
            if pin in vids or m.group(1) == pin or (m.group(1) and m.group(1) not in vids):
                return "contra", "other_version %s against PIN %s" % (",".join(vids), pin)
            if m.group(2) and m.group(2) != pin:
                return "contra", "relation judged against index version %s, PIN %s" % (m.group(2), pin)
            return "other", ""
        return "unknown", "relation %r" % (rel or None)

    @staticmethod
    def _excerpt_other(r, akt, pin):
        """True only when an excerpt row proves another version consistently: its relation names
        a real akt id equal to the official_url akt id and different from the PIN, any index id in
        the relation equals the PIN, and its version ids (when given) are real, include the named
        id and exclude the PIN. Anything contradictory or uncertain is False (quarantine)."""
        m = OTHER.match(str(r.get("version_relation") or ""))
        if not m or not m.group(1) or not REAL.match(m.group(1)):
            return False
        named = m.group(1)
        if not akt or akt != named or named == pin:
            return False
        if m.group(2) and m.group(2) != pin:
            return False
        vids = [str(v.get("version_id") or "") for v in r.get("versions") or []]
        if vids and (not all(REAL.match(v) for v in vids) or named not in vids or pin in vids):
            return False
        return True

    def __call__(self, path, data=None):
        act = V.act_of(path)
        if act not in V.TAX:
            return "emit", {"authority": "central_dispatcher"}
        ex, whole = self.by_file.get(path) or [], self.whole.get(act, [])
        if not ex and not whole and act not in self.excerpt_acts:
            if act in V.TAX:
                return "quarantine", {"act": act, "reason": "tax folder without map row"}
            return "emit", {}
        pin = self.pin_versions.get(act)
        info = {"act": act, "pin_version": pin, "partition": self.map_sha256[:16], "authority": "p7_map"}
        if not REAL.match(str(pin or "")):
            info["reason"] = "PIN version id missing"
            return "quarantine", info
        st = [(r, *self._whole_status(r, pin)) for r in whole]
        contra = [r["upstream_file"] + ": " + n for r, s, n in st if s == "contra"]
        if contra:
            info["upstream_file"], info["reason"] = sorted(r["upstream_file"] for r in whole), "contradictory version evidence: " + "; ".join(contra)
            return "quarantine", info
        cover = sorted(r["upstream_file"] for r, s, _ in st if s == "cover")
        if cover:
            info["upstream_file"], info["reason"] = cover, "whole act same_version %s" % pin
            if ex:
                info["upstream_other"] = sorted(r["upstream_file"] for r, _ in ex)
            return "profile", info
        unknown = sorted(r["upstream_file"] for r, s, _ in st if s == "unknown")
        if ex:
            return self._excerpt(ex, pin, data, info, unknown)
        if unknown:
            info["upstream_file"], info["reason"] = unknown, "whole act version unknown"
            return "quarantine", info
        info["upstream_other"] = sorted(r["upstream_file"] for r in whole)
        info["reason"] = "distinct history: upstream holds other versions only" if whole else "no upstream tree for this file"
        return "emit", info

    def _excerpt(self, ex, pin, data, info, unknown):
        files = sorted(r["upstream_file"] for r, _ in ex)
        info["upstream_file"] = files
        known = data is not None and all(f in self.upstream_sha for f in files)
        h = hashlib.sha256(data).hexdigest() if data is not None else None
        eq = sorted(r["upstream_file"] for r, _ in ex if self.upstream_sha.get(r["upstream_file"]) == h) if h else []
        if eq:
            info["upstream_file"], info["reason"] = eq, "excerpt bytes equal at PIN"
            if set(files) - set(eq):
                info["upstream_other"] = sorted(set(files) - set(eq))
            return "profile", info
        akts = [(AKT.search(r.get("official_url") or "") or [None, None])[1] for r, _ in ex]
        rels = [str(r.get("version_relation") or "") for r, _ in ex]
        if all(rl == "same_version" and not v for rl, (_, v) in zip(rels, ex)) and all(a == pin for a in akts):
            if known:
                info["reason"] = "contested: excerpt same_version at PIN but bytes differ"
                return "quarantine", info
            info["reason"] = "excerpt same_version at PIN %s" % pin
            return "profile", info
        if not unknown and all(self._excerpt_other(r, a, pin) for (r, _), a in zip(ex, akts)):
            info["upstream_other"] = info.pop("upstream_file")
            info["reason"] = "distinct history: excerpts other_version at %s" % ",".join(sorted(set(akts)))
            return "emit", info
        info["reason"] = "uncertain excerpt version: %s" % "; ".join(
            "%s %s %s%s" % (r["act"], rl or None, a, " " + v if v else "") for (r, v), rl, a in zip(ex, rels, akts))
        if known:
            info["reason"] += " (bytes differ; not proof of another legal version)"
        return "quarantine", info


def pin_versions(history, pin, acts):
    """act folder -> akt id named in its README at the PIN (the version the folder ends on)."""
    import subprocess
    out = {}
    for a in sorted(acts):
        r = subprocess.run(["git", "-C", history, "show", "%s:seadused/%s/README.md" % (pin, a)],
                           capture_output=True, timeout=60)
        m = AKT.search(r.stdout.decode("utf-8", "replace")) if r.returncode == 0 else None
        out[a] = m.group(1) if m else None
    return out


def upstream_sha(ast_dir):
    """upstream_file ("ee/<name>.json") -> source.sha256 of each tax tree in ast_dir (read only)."""
    import glob
    out = {}
    for f in sorted(glob.glob(os.path.join(ast_dir, "*.json"))):
        with open(f, encoding="utf-8") as fh:
            src = (json.load(fh).get("source") or {})
        if src.get("sha256"):
            out["ee/" + os.path.basename(f)] = src["sha256"]
    return out
