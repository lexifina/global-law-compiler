"""Pre-emit routing (fail closed), injectable into run.build_shard; pattern of glc-p2-ee 3a6eafe
compiler/frontends/ee_git/ownership.py.

A guard maps (rec, data) to exactly one route before any parsing:
  emit        parsed by adapter.emit;
  profile     the bytes equal the source of a tax-effort tree (the P7 map): not parsed here;
  quarantine  ownership is uncertain (claimed by another lane, path shared with a claim): kept
              as evidence with the reason, not parsed;
  held        no verified partition covers it (tax-like title, unit without a frozen claim,
              directory-per-act layout): kept as evidence, not parsed.
The tax partition with the tax effort (P7) is not verified for this family: a title that reads
as a tax act is held by default. The word list only holds files back; it never assigns a file
to another lane (no keyword-only reassignment)."""
from __future__ import annotations

from hashlib import sha256
import re

EMPTY_SHA256 = sha256(b"").hexdigest()

# words that mark a tax act title, by language; lower-cased match on the title only
TAX_WORDS = (
    r"\btax", r"\bvat\b", r"\bexcise", r"\bcustoms dut", r"\bsocial security contribution",
    r"\bvero", r"verolaki", r"arvonlisävero", r"tulovero", r"perintö- ja lahjavero", r"\bvalmiste",
    r"\badó", r"adótörvény", r"járulék", r"illeték",
    r"\bvergi", r"katma değer", r"gelir vergisi", r"harç",
    r"ضريبة", r"الضريبة", r"رسوم",
    r"\bdaň", r"\bdaně", r"\bdani\b", r"daňov", r"pojistné",
    r"belasting", r"\bbtw\b", r"accijns", r"registratierecht", r"successierecht",
    r"φόρο", r"φορολογ", r"φπα",
    r"税", r"關稅", r"关税",
    r"\bimpôt", r"\btaxe\b", r"\btva\b", r"\bimpuesto", r"\bimposto", r"\bsteuer", r"\bpodat",
)
TAX = re.compile("|".join(TAX_WORDS), re.I)


class Guard:
    """claims: unit -> reason for units another lane holds; claimed_paths: set of (unit_root, path)."""

    def __init__(self, frozen_units, claims=None, claimed_paths=None, tax_sha=None, tax_acts=None):
        self.frozen = set(frozen_units)
        self.tax_acts = dict(tax_acts or {})     # (cc, year, number) -> [tax-effort tree names]
        self.claims = dict(claims or {})
        self.claimed_paths = set(claimed_paths or ())
        self.tax_sha = dict(tax_sha or {})
        self.tax_sha.pop(EMPTY_SHA256, None)  # missing source, not a profile match

    def __call__(self, rec, data=None, is_dir=False):
        u = rec["unit"]
        if u not in self.frozen:
            return "held", {"reason": "unit_not_in_frozen_manifest"}
        if u in self.claims:
            return "quarantine", {"reason": "unit_claimed", "by": self.claims[u]}
        if (rec.get("root"), rec["path"]) in self.claimed_paths:
            return "quarantine", {"reason": "path_claimed_by_other_lane"}
        if is_dir:
            return "held", {"reason": "directory_per_act_layout_not_this_family"}
        if data and self.tax_sha:
            h = sha256(data).hexdigest()
            if h in self.tax_sha:
                return "profile", {"upstream_file": self.tax_sha[h]}
        hit = self.act_identity(rec)
        if hit:
            return hit
        if TAX.search(rec.get("title") or ""):
            return "held", {"reason": "ownership_partition_unverified", "rule": "tax_title"}
        return "emit", {}


ACT_ADDR = re.compile(r"laws/(\d{4})/(\d{1,5})(?:/|$)")
TREE_ACT = re.compile(r"(?:^|/)n(\d{1,5})_(\d{4})_(.*)$")


def tax_acts_of(rows):
    """rows: (cc, tree name) pairs from the P7 map; returns (cc, year, number) -> [tree names]."""
    out = {}
    for cc, tree in rows:
        m = TREE_ACT.search(tree)
        if m:
            out.setdefault((cc.lower(), m.group(2), m.group(1)), []).append(tree)
    return out


def act_identity(self, rec):
    """The same act as a tax-effort tree, whatever its bytes. A text-layer tree is the whole act
    (profile, not parsed here); a tree of some articles leaves the act unpartitioned (held)."""
    if not self.tax_acts:
        return None
    m = ACT_ADDR.match(rec.get("act") or "")
    if not m:
        return None
    u = rec["unit"]
    if not u.startswith("n:") or "-" in u:   # the tax-effort trees are national acts
        return None
    cc = u[2:].lower()
    trees = self.tax_acts.get((cc, m.group(1), m.group(2)))
    if not trees:
        return None
    whole = [t for t in trees if TREE_ACT.search(t).group(3).startswith("text-layer")]
    if whole:
        return "profile", {"upstream_file": whole[0], "rule": "act_identity"}
    return "held", {"reason": "tax_tree_covers_part_of_act", "rule": "act_identity",
                    "upstream_files": sorted(trees)}


Guard.act_identity = act_identity
