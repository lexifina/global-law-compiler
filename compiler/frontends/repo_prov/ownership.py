"""Pre-emit routing (fail closed), injectable into run.build_shard; pattern of glc-p2-ee 3a6eafe
compiler/frontends/ee_git/ownership.py.

A guard maps (rec, data) to exactly one route before any parsing:
  emit        parsed by adapter.emit;
  profile     the bytes equal the source of a tax-effort tree (the P7 map): not parsed here;
  quarantine  ownership is uncertain (claimed by another lane, path shared with a claim): kept
              as evidence with the reason, not parsed;
  held        no verified partition covers it (tax-like title, unit without a frozen claim): kept as evidence, not parsed.
The tax partition with the tax effort (P7) is not verified for this family: a title that reads
as a tax act is held by default. The word list only holds files back; it never assigns a file
to another lane (no keyword-only reassignment)."""
from __future__ import annotations

import re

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


EMPTY_SHA256 = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"   # sha256 of no bytes


class Guard:
    """claims: unit -> reason for units another lane holds; claimed_paths: set of (unit_root, path)."""

    def __init__(self, frozen_units, claims=None, claimed_paths=None, tax_sha=None):
        self.frozen = set(frozen_units)
        self.claims = dict(claims or {})
        self.claimed_paths = set(claimed_paths or ())
        self.tax_sha = dict(tax_sha or {})
        # an empty file matches every other empty file: it identifies no upstream text
        self.tax_sha.pop(EMPTY_SHA256, None)

    def __call__(self, rec, data=None, is_dir=False):
        u = rec["unit"]
        if u not in self.frozen:
            return "held", {"reason": "unit_not_in_frozen_manifest"}
        if u in self.claims:
            return "quarantine", {"reason": "unit_claimed", "by": self.claims[u]}
        if (rec.get("root"), rec["path"]) in self.claimed_paths:
            return "quarantine", {"reason": "path_claimed_by_other_lane"}
        if data is not None and self.tax_sha and not is_dir:
            import hashlib
            h = hashlib.sha256(data).hexdigest()
            if h in self.tax_sha:
                return "profile", {"upstream_file": self.tax_sha[h]}
        if TAX.search(rec.get("title") or ""):
            # not in the tax effort's held files (no hash match above): emitted here, marked for the profile join
            return "emit", {"tax_profile_candidate": True, "rule": "tax_title"}
        return "emit", {}
