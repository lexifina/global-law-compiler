"""Planted faults (step 0 acceptance: "every planted fault is rejected").

Every refusal code raised under compiler/ids has at least one plant here. A plant is a pair:
a control, which the code accepts, and the same call with one fault, which is refused with
exactly that code. A plant on a store also shows that the refusal left the stores unchanged.
The codes are counted from the source, so a new code without a plant fails this file.

Limit, stated: "stores unchanged" is compared only where the world has stores(). A plant without a
world is a pure call. In a world without stores() the fault is itself a change made to stored bytes
behind the interface, so there is nothing to compare: such a plant shows the refusal and its code only."""
import ast
import os
import re
import tempfile
from pathlib import Path

import pytest

from compiler.ids import canon, context, crosswalk, keys, lineage, manifest, registry, resolver, spans, tombstone
from compiler.ids.canon import IdentityError, hashed_key, sha256_hex

IDS = Path(canon.__file__).parent
# the argument that carries the code, per call that raises with a code passed in
CODE_ARG = {"IdentityError": 0, "ordered": 1, "_text": 1, "_lines": 1, "_plain": 1, "own": 2}
BUILT = {"aliases_removed", "lineage_removed"}  # manifest.check: name + "_removed"
WORD = re.compile(r"[a-z][a-z0-9_]+")
PLANTS = {}


def source_codes():
    """Every refusal code written under compiler/ids, with the files that raise it."""
    found = {c: {"manifest.py"} for c in BUILT}
    for path in sorted(IDS.glob("*.py")):
        for call in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if type(call) is not ast.Call:
                continue
            name = getattr(call.func, "id", getattr(call.func, "attr", None))
            at = CODE_ARG.get(name)
            if at is None or len(call.args) <= at:
                continue
            arg = call.args[at]
            if type(arg) is ast.Constant and type(arg.value) is str and WORD.fullmatch(arg.value):
                found.setdefault(arg.value, set()).add(path.name)
    return found


def plant(code, control, fault, world=None):
    """Register one plant. With `world`, both calls take a fresh world built by it."""
    PLANTS.setdefault(code, []).append((control, fault, world))


def snap(w):
    return w.stores() if hasattr(w, "stores") else None


def run(control, fault, world):
    """(code raised by the fault or None, stores unchanged by the refusal). The control must pass."""
    if world is None:
        control()
        w = before = None
    else:
        control(world())
        w = world()
        before = snap(w)
    try:
        fault(w) if world is not None else fault()
    except IdentityError as e:
        return e.code, snap(w) == before if world is not None else True
    return None, True


H = "ab" * 32
EV = {"text": H, "start": 0, "end": 1}
NOW = "2026-12-15T00:00:00Z"


# ---- hashing and the hashed keys (canon, keys)
def other_unicode():
    was = canon.UNICODE_VERSION
    canon.UNICODE_VERSION = "14.0.0" if was != "14.0.0" else "13.0.0"
    try:
        canon.check_runtime()
    finally:
        canon.UNICODE_VERSION = was


SPEC = dict.fromkeys(keys.BUILD_SPEC_FIELDS, H)
M = keys.rendition_key("x", "plain_text", [(H, "identity@1")])
T = keys.tree_key("w", "x", M, SPEC)
C = keys.content_key("words")
ABC = sha256_hex(b"abc")
E2 = sha256_hex("\u00e9".encode())
TEXTS = {ABC: b"abc", E2: "\u00e9".encode()}
PAIRS = spans.interval_pairs(b"abc", b"xabc", [(0, 3, 1, 4)], "diff")
ACQ = keys.acquisition_key(H, "hold", "p/a.md", "commit", "abc")

for code_, control_, fault_ in [
    ("unicode_version", canon.check_runtime, other_unicode),
    ("not_nfc", lambda: canon.digest("d", ["\u00e9"]), lambda: canon.digest("d", ["e\u0301"])),
    ("bad_part", lambda: canon.norm_text("a  b"), lambda: canon.norm_text(5)),
    ("bad_json_key", lambda: canon.canonical_json({"a": 1}), lambda: canon.canonical_json({1: "a"})),
    ("float_in_row", lambda: canon.canonical_json({"a": 1}), lambda: canon.canonical_json({"a": 1.5})),
    ("bad_json_value", lambda: canon.canonical_json({"a": None}), lambda: canon.canonical_json({"a": object()})),
    ("text_not_utf8", lambda: keys.text_key(b"a\n"), lambda: keys.text_key(b"\xff\n")),
    ("text_line_ends", lambda: keys.text_key(b"a\n"), lambda: keys.text_key(b"a\r\n")),
    ("text_not_nfc", lambda: keys.text_key("\u00e9".encode()), lambda: keys.text_key("e\u0301".encode())),
    ("bad_source_key", lambda: keys.acquisition_key(H, "hold", "p", "commit", "abc"),
     lambda: keys.acquisition_key("zz", "hold", "p", "commit", "abc")),
    ("bad_revision", lambda: keys.acquisition_key(H, "hold", "p", "commit", "abc"),
     lambda: keys.acquisition_key(H, "hold", "p", "branch", "abc")),
    ("bad_revision", lambda: keys.acquisition_key(H, "hold", "p", "release", "1"),
     lambda: keys.acquisition_key(H, "hold", "p", "release", "")),
    ("bad_acquisition", lambda: keys.acquisition_key(H, "hold", "p", "commit", "abc"),
     lambda: keys.acquisition_key(H, "", "p", "commit", "abc")),
    ("bad_format", lambda: keys.rendition_key("x", "plain_text", [(H, "identity@1")]),
     lambda: keys.rendition_key("x", "paper", [(H, "identity@1")])),
    ("no_components", lambda: keys.rendition_key("x", "plain_text", [(H, "identity@1")]),
     lambda: keys.rendition_key("x", "plain_text", [])),
    ("bad_component", lambda: keys.rendition_key("x", "plain_text", [(H, "identity@1")]),
     lambda: keys.rendition_key("x", "plain_text", [("zz", "identity@1")])),
    ("bad_expression_key", lambda: keys.rendition_key("x", "plain_text", [(H, "identity@1")]),
     lambda: keys.rendition_key("", "plain_text", [(H, "identity@1")])),
    ("tree_key_field", lambda: keys.tree_key("w", "x", M, SPEC),
     lambda: keys.tree_key("w", "x", M, {f: v for f, v in SPEC.items() if f != "rules"})),
    ("tree_key_field", lambda: keys.tree_key("w", "x", M, SPEC),
     lambda: keys.tree_key("w", "x", M, dict(SPEC, run="r1"))),
    ("bad_rendition_key", lambda: keys.tree_key("w", "x", M, SPEC), lambda: keys.tree_key("w", "x", "m:zz", SPEC)),
    ("bad_work_key", lambda: keys.tree_key("w", "x", M, SPEC), lambda: keys.tree_key("", "x", M, SPEC)),
    ("bad_tree_key", lambda: keys.node_key(T, [1, 2]), lambda: keys.node_key("t:zz", [1, 2])),
    ("bad_ord", lambda: keys.node_key(T, [1, 2]), lambda: keys.node_key(T, [1, 0])),
    ("bad_content_key", lambda: keys.subtree_key(C, "article", []), lambda: keys.subtree_key("c:zz", "article", [])),
    ("bad_kind", lambda: keys.subtree_key(C, "article", []), lambda: keys.subtree_key(C, "", [])),
    ("bad_child", lambda: keys.subtree_key(C, "article", []), lambda: keys.subtree_key(C, "article", [("1",)])),
    ("bad_run", lambda: keys.run_key("1", "a", "g", "s"), lambda: keys.run_key("1", "", "g", "s")),
    ("span_form", lambda: keys.enacted_text(TEXTS, [(ABC, 0, 3)]), lambda: keys.enacted_text(TEXTS, [(ABC, 0)])),
]:
    plant(code_, control_, fault_)


def plants(rows, world=None):
    for code_, control_, fault_ in rows:
        plant(code_, control_, fault_, world)


# ---- text records and spans (spans): offsets are bytes of a registered text made by a named extractor
def rec(text=b"abc", source=b"abc", extractor="identity@1", config=H, method="as_received", page_map=None,
        acquisition=None):
    return spans.text_record(text, source, extractor, config, method, page_map, acquisition)


def paged(page_map, text=b"abc", extractor="layer@24.02"):
    return rec(text, b"%PDF-1.7", extractor, H, "text_layer", page_map)


def span(s, texts=TEXTS, **kw):
    return lambda: spans.check_span(s, texts, **kw)


def pairs(quads, method="diff", new=b"xabc"):
    return lambda: spans.interval_pairs(b"abc", new, quads, method)


CUT = spans.interval_pairs(b"abc", b"abxc", [(0, 2, 0, 2), (2, 3, 3, 4)], "diff")
plants([
    ("bad_method", rec, lambda: rec(method="guess")),
    ("extractor_version", rec, lambda: rec(extractor="identity")),
    ("extractor_version", lambda: paged([(1, 0, 3)]), lambda: paged([(1, 0, 3)], extractor="@24.02")),
    ("extractor_config", rec, lambda: rec(config="zz")),
    ("bad_acquisition", lambda: rec(acquisition=ACQ), lambda: rec(acquisition="q:zz")),
    ("identity_text", rec, lambda: rec(source=b"abd")),
    ("identity_text", rec, lambda: rec(extractor="strip@1")),
    ("bad_page_map", lambda: paged([(1, 0, 3)]), lambda: paged([(1, 0, 2)])),
    ("bad_page_map", lambda: paged([(1, 0, 1), (2, 1, 3)]), lambda: paged([(2, 0, 1), (1, 1, 3)])),
    ("bad_page_map", lambda: paged([(1, 0, 3)]), lambda: paged(None)),
    ("bad_page_map", rec, lambda: rec(page_map=[(1, 0, 3)])),
    ("bad_page_map", lambda: paged([(1, 0, 2)], "\u00e9".encode()),
     lambda: paged([(1, 0, 1), (2, 1, 2)], "\u00e9".encode())),
    ("span_unit", span((ABC, 0, 3)), span((ABC, 0, 3), unit="characters")),
    ("span_form", span((ABC, 0, 3)), span((ABC, 0))),
    ("span_unregistered_text", span((ABC, 0, 3)), span((H, 0, 1))),
    ("span_not_integer", span((ABC, 0, 3)), span((ABC, 0, "3"))),
    ("span_out_of_range", span((ABC, 0, 3)), span((ABC, 0, 4))),
    ("span_out_of_range", span((ABC, 1, 2)), span((ABC, 2, 1))),
    ("span_utf8_boundary", span((E2, 0, 2)), span((E2, 0, 1))),
    ("not_utf8", lambda: spans.chars_to_bytes(b"abc", 0, 1), lambda: spans.chars_to_bytes(b"\xff", 0, 1)),
    ("alignment_failed", pairs([(0, 3, 1, 4)]), pairs([(0, 3, 0, 3)])),
    ("alignment_failed", pairs([(0, 3, 1, 4)]), pairs([(0, 3, 1, 4)], method="")),
    ("alignment_failed", pairs([(0, 3, 1, 4)]), pairs([(0, 3, 1)])),
    ("unresolved_alignment", lambda: spans.migrate_span((ABC, 0, 3), PAIRS), lambda: spans.migrate_span((ABC, 0, 3), [])),
    ("unresolved_alignment", lambda: spans.migrate_span((ABC, 0, 2), CUT), lambda: spans.migrate_span((ABC, 0, 3), CUT)),
])


# ---- tombstones: a withdrawal is a row that never goes away
def tomb(subject=H, kind="source", on="2021-01-01", at=NOW, basis="publisher", reason="publisher_removed", by=None,
         kept=False):
    return tombstone.tombstone(subject, kind, on, at, basis, reason, by, kept)


Z = tomb()["tombstone_id"]
plants([
    ("tombstone_subject", tomb, lambda: tomb(kind="act")),
    ("tombstone_subject", tomb, lambda: tomb(subject="zz")),
    ("tombstone_reason", tomb, lambda: tomb(reason="repealed")),
    ("tombstone_observed_at", tomb, lambda: tomb(at="2026-12-15")),
    ("tombstone_date_basis", tomb, lambda: tomb(basis="guess")),
    ("tombstone_date", lambda: tomb(on=None, basis="first_seen_absent"), lambda: tomb(on=None)),
    ("tombstone_date", tomb, lambda: tomb(on="2021-02-30")),
    ("tombstone_by", lambda: tomb(by="act/2"), lambda: tomb(by="act\n2")),
    ("tombstone_text_retained", tomb, lambda: tomb(kept=1)),
    ("tombstone_removed", lambda: tombstone.Tombstones([tomb()]).check_extends([tomb()]),
     lambda: tombstone.Tombstones([tomb()]).check_extends([tomb(reason="licence")])),
    ("revoked_text_served", lambda: tombstone.Tombstones([tomb()]).check_served([ABC]),
     lambda: tombstone.Tombstones([tomb()]).check_served([H])),
    ("bad_source_key", lambda: tombstone.Tombstones([tomb()]).check_served([ABC]),
     lambda: tombstone.Tombstones([tomb()]).check_served([ABC.upper()])),
])


# ---- the key registry (registry): append-only, never reused, never positional
def chained(rows):
    """A registry blob of these rows with a correct chain, so that only the planted fault is wrong."""
    out, prev = [], registry.GENESIS
    for i, row in enumerate(rows, 1):
        row = dict({k: v for k, v in row.items() if k not in ("seq", "prev", "hash")}, seq=i, prev=prev)
        row["hash"] = prev = registry.row_hash(row)
        out.append(canon.frozen(row) + b"\n")
    return b"".join(out)


class Reg:
    """A work and two provisions, the first provision retired."""

    def __init__(self):
        self.r = registry.Registry()
        self.a = self.r.mint("work", "first_seen", "g1")
        self.b = self.r.mint("provision", "first_seen", "g1")
        self.c = self.r.mint("provision", "first_seen", "g1")
        self.r.retire(self.b, Z, "g2")
        self.blob = self.r.snapshot()
        self.rows = [canon.thawed(x) for x in self.blob.split(b"\n")[:-1]]

    def stores(self):
        return tuple(self.r._rows), self.r.head()

    def read(self, change):
        return registry.from_blob(chained(change([dict(r) for r in self.rows])))


class RegFile:
    """A registry kept in a file; `other` is a second writer on the same file."""

    def __init__(self):
        self.dir = tempfile.TemporaryDirectory()
        self.p = os.path.join(self.dir.name, "registry.jsonl")
        self.r = registry.Registry(self.p)
        self.r.mint("work", "first_seen", "g1")

    def stores(self):
        return tuple(self.r._rows), self.r.head()

    def other(self):
        registry.Registry(self.p).mint("work", "first_seen", "g1")
        return self.r


def edit(i, **fields):
    def change(rows):
        rows[i].update(fields)
        return rows
    return change


class RegOpen:
    """The same registry, for plants where the fault itself is a change made behind the interface."""

    def __init__(self):
        self.__dict__.update(Reg().__dict__)


def tamper(w):
    w.r._rows[0] = w.r._rows[0].replace(b'"work"', b'"provision"')
    return w.r


FAR = registry.key_token("provision", 99)
whole = lambda w: registry.from_blob(w.blob)
same = lambda w: w.read(lambda rows: rows)
plants([
    ("registry_blob", whole, lambda w: registry.from_blob(w.blob[:-1])),
    ("registry_blob", whole, lambda w: registry.from_blob(w.blob.decode())),
    ("registry_blob", whole, lambda w: registry.from_blob(w.blob + b"{\n")),
    ("registry_blob", whole, lambda w: registry.from_blob(w.blob.replace(b'":', b'": ', 1))),
    ("registry_blob", whole, lambda w: registry.from_blob(w.blob + b"\n")),
    ("registry_op", same, lambda w: w.read(edit(1, op="drop"))),
    ("registry_row", whole, lambda w: registry.from_blob(w.blob + b"[1]\n")),
    ("registry_row", same, lambda w: w.read(edit(1, note="x"))),
    ("registry_row", same, lambda w: w.read(edit(1, reason="First seen"))),
    ("registry_chain", whole, lambda w: registry.from_blob(w.blob.replace(b'"first_seen"', b'"split"', 1))),
    ("registry_chain", whole, lambda w: registry.from_blob(b"\n".join(w.blob.split(b"\n")[1:]))),
    ("key_reused", same, lambda w: w.read(lambda rows: rows + [rows[0]])),
    ("key_not_minted_here", same, lambda w: w.read(edit(2, key=FAR))),
    ("key_not_minted_here", same, lambda w: w.read(edit(2, kind="work"))),
    ("bad_retire", same, lambda w: w.read(lambda rows: rows + [rows[3]])),
    ("bad_retire", same, lambda w: w.read(edit(3, key=FAR))),
    ("bad_retire", lambda w: w.r.retire(w.c, Z, "g3"), lambda w: w.r.retire(w.c, "gone", "g3")),
    ("bad_retire", lambda w: w.r.retire(w.c, Z, "g3"), lambda w: w.r.retire(w.c, Z, "")),
    ("already_retired", lambda w: w.r.retire(w.c, Z, "g3"), lambda w: w.r.retire(w.b, Z, "g3")),
    ("unregistered_key", lambda w: w.r.require(w.a), lambda w: w.r.require(FAR)),
    ("unregistered_key", lambda w: w.r.require(w.a, "work"), lambda w: w.r.require(w.a, "provision")),
    ("unregistered_key", lambda w: w.r.retire(w.c, Z, "g3"), lambda w: w.r.retire(FAR, Z, "g3")),
    ("registry_pin", lambda w: w.r.verify_against(w.r.head()), lambda w: w.r.verify_against({"seq": 1})),
    ("registry_pin", lambda w: w.r.verify_against(w.r.head()),
     lambda w: w.r.verify_against(dict(w.r.head(), seq=True))),
    ("registry_not_append_only", lambda w: w.r.verify_against(w.r.head()),
     lambda w: w.r.verify_against({"seq": 9, "hash": H})),
    ("registry_not_append_only", lambda w: w.r.verify_against(w.r.head()),
     lambda w: w.r.verify_against({"seq": 1, "hash": H})),
    ("bad_kind", lambda w: w.r.mint("work", "first_seen", "g3"), lambda w: w.r.mint("node", "first_seen", "g3")),
    ("bad_reason", lambda w: w.r.mint("work", "split", "g3"), lambda w: w.r.mint("work", "First seen", "g3")),
    ("bad_generation", lambda w: w.r.mint("work", "first_seen", 3), lambda w: w.r.mint("work", "first_seen", -1)),
    ("bad_generation", lambda w: w.r.mint("work", "first_seen", "g3"), lambda w: w.r.mint("work", "first_seen", "g 3")),
], Reg)
plants([
    ("registry_not_append_only", lambda w: w.r.mint("work", "first_seen", "g1"),
     lambda w: w.other().mint("work", "first_seen", "g1")),
], RegFile)
plants([
    ("registry_chain", lambda w: w.r.snapshot(), lambda w: tamper(w).snapshot()),
    ("registry_chain", lambda w: w.r.verify_against(w.r.head()), lambda w: tamper(w).verify_against(w.r.head())),
], RegOpen)


# ---- lineage (lineage): renumbered, moved, split, merged; an event is written once and never edited
def ev(relation="renumbered", pre=("A",), suc=("B",), date=None, source="publisher_marks", evidence=None,
       confidence=None, supersedes=None, step=("w", "v1", "v2")):
    return lineage.event(*step, relation, list(pre), list(suc), date, source,
                         dict(EV) if evidence is None else evidence, confidence, supersedes)


def cand(pre=("A",), suc=("B",), **kw):
    return ev(pre=pre, suc=suc, source="text_comparison", confidence=1000, **kw)


def forged_state():
    row = dict(cand(("C",), ("D",)), state="accepted")
    row["event_id"] = lineage.event_key(row)
    return row


class Log:
    """A log that holds one accepted renumbering, A to B."""

    def __init__(self):
        self.first = ev()
        self.log = lineage.Lineage([self.first])
        self.id = self.first["event_id"]

    def stores(self):
        return self.log.snapshot()


OFF = ev(pre=("X",), suc=("Y",))["event_id"]          # a well-formed event key that no log here holds
split = lambda: ev("split", ("A",), ("B", "C"))
merged = lambda: ev("merged", ("A", "B"), ("C",))
plants([
    ("lineage_step", ev, lambda: ev(step=("w", "v1", "v1"))),
    ("lineage_step", ev, lambda: ev(step=("", "v1", "v2"))),
    ("lineage_step", ev, lambda: ev(step=("w", "v1", "e\u0301"))),
    ("lineage_relation", ev, lambda: ev(relation="same")),
    ("lineage_relation", ev, lambda: ev(relation="repealed")),
    ("lineage_source", ev, lambda: ev(source="guess")),
    ("lineage_no_evidence", ev, lambda: ev(evidence={})),
    ("lineage_no_evidence", lambda: ev(source="reader_confirmed", evidence={"review": "r1"}),
     lambda: ev(evidence={"review": "r1"})),
    ("lineage_no_evidence", ev, lambda: ev(evidence={"text": H, "start": 5, "end": 5})),
    ("lineage_confidence", cand, lambda: ev(source="text_comparison")),
    ("lineage_confidence", cand, lambda: ev(source="text_comparison", confidence=1001)),
    ("lineage_confidence", cand, lambda: ev(source="text_comparison", confidence=0.9)),
    ("lineage_confidence", ev, lambda: ev(confidence=900)),
    ("lineage_shape", split, lambda: ev("split", ("A",), ("B",))),
    ("lineage_shape", split, lambda: ev("split", ("A",), ("B", "B"))),
    ("lineage_shape", split, lambda: ev("split", ("A", "D"), ("B", "C"))),
    ("lineage_shape", merged, lambda: ev("merged", ("A",), ("C",))),
    ("lineage_shape", merged, lambda: ev("merged", ("A", "B"), ("C", "D"))),
    ("lineage_shape", ev, lambda: ev(pre=("A",), suc=("A",))),
    ("lineage_shape", lambda: ev("moved", ("A",), ("B",)), lambda: ev("moved", ("A",), ("B", "C"))),
    ("lineage_date", lambda: ev(date="2024-02-29"), lambda: ev(date="2025-02-29")),
    ("lineage_date", lambda: ev(date="2024-02-29"), lambda: ev(date="2024-2-29")),
    ("lineage_supersedes", lambda: ev(supersedes=OFF), lambda: ev(supersedes="zz")),
])
fresh = lambda w: w.log.add(ev(pre=("C",), suc=("D",)))
fix = lambda w: w.log.add(ev(pre=("A",), suc=("C",), supersedes=w.id))
reread = lambda w: lineage.Lineage.from_blob(w.log.snapshot())
plants([
    ("lineage_supersedes", fix, lambda w: w.log.add(ev(pre=("A",), suc=("C",), supersedes=OFF))),
    ("lineage_supersedes", fix, lambda w: w.log.add(cand(("A",), ("C",), supersedes=w.id))),
    ("lineage_supersedes", fix,
     lambda w: w.log.add(ev(pre=("A",), suc=("C",), supersedes=w.id, step=("w", "v1", "v3")))),
    ("lineage_conflict", fresh, lambda w: w.log.add(ev(pre=("C",), suc=("B",)))),
    ("lineage_conflict", fresh, lambda w: w.log.add(ev(pre=("A",), suc=("D",)))),
    ("lineage_conflict", fresh, lambda w: w.log.add(ev("split", ("A",), ("C", "D")))),
    ("lineage_changed", fresh, lambda w: w.log.add(dict(ev(pre=("C",), suc=("D",)), date="2021-01-01"))),
    ("lineage_changed", fresh, lambda w: w.log.add(dict(ev(pre=("C",), suc=("D",)), note="x"))),
    ("lineage_changed", fresh, lambda w: w.log.add([ev(pre=("C",), suc=("D",))])),
    ("lineage_changed", reread, lambda w: lineage.Lineage.from_blob(w.log.snapshot()[:-1])),
    ("lineage_changed", reread, lambda w: lineage.Lineage.from_blob(w.log.snapshot() * 2)),
    ("lineage_changed", reread, lambda w: lineage.Lineage.from_blob(w.log.snapshot().replace(b'":', b'": ', 1))),
    ("lineage_state", lambda w: w.log.add(cand(("C",), ("D",))), lambda w: w.log.add(forged_state())),
], Log)


class LogFixed(Log):
    """The same log after its renumbering was corrected once (A to C supersedes A to B)."""

    def __init__(self):
        super().__init__()
        self.fixed = self.log.add(ev(pre=("A",), suc=("C",), supersedes=self.id))


# a correction names the event in force, never one that was already corrected
plant("lineage_supersedes",
      lambda w: w.log.add(ev(pre=("A",), suc=("E",), supersedes=w.fixed["event_id"])),
      lambda w: w.log.add(ev(pre=("A",), suc=("E",), supersedes=w.id)), LogFixed)


# ---- the crosswalk (crosswalk): aliases and the occurrence rows of each generation
KINDS = ("work", "expression", "expression", "provision", "provision", "provision")


def xnode(n, tree="tree"):
    return hashed_key("node", [tree, n])


def xwords(s):
    return hashed_key("pexpr", [s])


def xocc(**kw):
    row = dict.fromkeys(crosswalk.OCC_FIELDS)
    row.update(flags=[], candidates=[], basis="first_seen")
    row.update(kw)
    return row


def xnew(w, key, n=1, text="words", gen="g", version=None):
    return xocc(generation=gen, work=w.w, version=version or w.v, new_occurrence=xnode(n), address=str(n),
                pexpr=xwords(text), label=str(n), provision_key=key, outcome="new")


def xstep(prev, outcome, n, gen="g2", **kw):
    """A row of the next generation whose old side repeats `prev`."""
    row = xocc(generation=gen, previous_generation=prev["generation"], work=prev["work"],
               from_version=prev["version"], version=prev["version"], old_occurrence=prev["new_occurrence"],
               old_address=prev["address"], old_pexpr=prev["pexpr"], new_occurrence=xnode(n, "tree2"),
               address=prev["address"], pexpr=prev["pexpr"], label=prev["label"],
               provision_key=prev["provision_key"], outcome=outcome, basis="same_words")
    row.update(kw)
    return row


def xgone(prev, outcome):
    return xstep(prev, outcome, 0, new_occurrence=None, address=None, pexpr=None, label=None, basis="not_found")


def xamb(w, cands, n=1):
    return xocc(generation="g", work=w.w, version=w.v, new_occurrence=xnode(n), address=str(n),
                pexpr=xwords("words"), label=str(n), outcome="ambiguous", candidates=sorted(cands),
                basis="same_words")


def xsettle(w, cands, key, n=9):
    return dict(xamb(w, cands, n), outcome="settled", provision_key=key, basis="reader_confirmed")


def al(w, target=None, value="one", **kw):
    return crosswalk.alias("pub", "s", value, target or w.a, EV, **kw)


class X:
    """One alias (closed at the end of 2020), provision a seen in generation g, one open ambiguous row."""

    def __init__(self):
        self.reg = registry.Registry()
        self.w, self.v, self.v2, self.a, self.b, self.c = [self.reg.mint(k, "first_seen", "g") for k in KINDS]
        self.x = crosswalk.Crosswalk(self.reg)
        self.x.add_alias(al(self, valid_to="2020-12-31"))
        self.first = self.x.add_occurrence(xnew(self, self.a))
        self.x.add_occurrence(xamb(self, [self.b, self.c], 9))

    def stores(self):
        return self.x.alias_snapshot(), self.x.snapshot(), tuple(self.reg._rows)


class XOpen:
    """The same crosswalk, for plants where the fault itself is a change made behind the interface."""

    def __init__(self):
        self.__dict__.update(X().__dict__)


class XOrder(X):
    """Generation g comes before h in this tree: provision a was carried from g to h."""

    def __init__(self):
        super().__init__()
        self.second = self.x.add_occurrence(xnew(self, self.b, 2, "two", "h"))
        self.x.add_occurrence(xstep(self.first, "kept", 1, "h"))


class XSettled(X):
    """The ambiguous row was settled once, for provision b."""

    def __init__(self):
        super().__init__()
        self.x.add_occurrence(xsettle(self, [self.b, self.c], self.b))


def xtamper(w, log, old, new):
    rows = getattr(w.x, log)
    rows[0] = rows[0].replace(old, new)
    return w.x


xadd = lambda w, row: w.x.add_occurrence(row)
xload = lambda w, cut=None, twice=None: crosswalk.Crosswalk.from_blobs(
    w.reg, *[(b[:-1] if cut == i else b) * (2 if twice == i else 1)
             for i, b in enumerate((w.x.alias_snapshot(), w.x.snapshot()))])
plants([
    ("alias_field", al, lambda w: crosswalk.alias("", "s", "one", w.a, EV)),
    ("alias_field", al, lambda w: crosswalk.alias("pub", "", "one", w.a, EV)),
    ("alias_field", al, lambda w: crosswalk.alias("pub", "s", "", w.a, EV)),
    ("alias_field", al, lambda w: al(w, target="provision 1")),
    ("alias_field", al, lambda w: al(w, well_formed=1)),
    ("alias_field", al, lambda w: al(w, shared="no")),
    ("alias_field", lambda w: w.x.add_alias(al(w, value="two")),
     lambda w: w.x.add_alias(dict(al(w, value="two"), note="x"))),
    ("alias_field", lambda w: w.x.lookup("s", "one"), lambda w: w.x.lookup("", "one")),
    ("alias_no_evidence", al, lambda w: crosswalk.alias("pub", "s", "one", w.a, {})),
    ("alias_no_evidence", al, lambda w: crosswalk.alias("pub", "s", "one", w.a, None)),
    ("alias_date", lambda w: al(w, valid_from="2024-02-29"), lambda w: al(w, valid_from="2025-02-29")),
    ("alias_date", lambda w: al(w, valid_from="2021-01-01", valid_to="2021-01-01"),
     lambda w: al(w, valid_from="2021-01-02", valid_to="2021-01-01")),
    ("alias_date", lambda w: w.x.lookup("s", "one", at="2024-02-29"),
     lambda w: w.x.lookup("s", "one", at="2024-2-29")),
    ("alias_two_targets", lambda w: w.x.add_alias(al(w, w.b, valid_from="2021-01-01")),
     lambda w: w.x.add_alias(al(w, w.b, valid_from="2020-12-31"))),
    ("alias_two_targets", lambda w: w.x.add_alias(al(w, w.b, value="two")), lambda w: w.x.add_alias(al(w, w.b))),
    ("alias_changed", xload, lambda w: xload(w, cut=0)),
    ("alias_changed", xload, lambda w: xload(w, twice=0)),
    ("crosswalk_changed", xload, lambda w: xload(w, cut=1)),
    ("crosswalk_changed", xload, lambda w: xload(w, twice=1)),
    ("crosswalk_conflict", lambda w: xadd(w, xnew(w, w.b, 2)), lambda w: xadd(w, xnew(w, w.b))),
    ("crosswalk_conflict", lambda w: xadd(w, xamb(w, [w.b, w.c], 2)), lambda w: xadd(w, xamb(w, [w.b, w.c]))),
    ("crosswalk_conflict", lambda w: xadd(w, xnew(w, w.b, 2)), lambda w: xadd(w, xnew(w, w.a, 2))),
    ("crosswalk_conflict", lambda w: xadd(w, xnew(w, w.b, 2, version=w.v2)),
     lambda w: xadd(w, xnew(w, w.b, 1, version=w.v2))),
    ("crosswalk_ambiguous_keyed", lambda w: xadd(w, xamb(w, [w.b, w.c], 2)),
     lambda w: xadd(w, dict(xamb(w, [w.b, w.c], 2), provision_key=w.b))),
    ("crosswalk_ambiguous_keyed", lambda w: xadd(w, xamb(w, [w.b, w.c], 2)), lambda w: xadd(w, xamb(w, [], 2))),
    ("crosswalk_no_old", lambda w: xadd(w, xstep(w.first, "kept", 1)),
     lambda w: xadd(w, xstep(xnew(w, w.b, 5), "kept", 5))),
    ("crosswalk_settle", lambda w: xadd(w, xsettle(w, [w.b, w.c], w.b)),
     lambda w: xadd(w, xsettle(w, [w.b, w.c], w.b, 3))),
    ("crosswalk_settle", lambda w: xadd(w, xsettle(w, [w.b, w.c], w.b)), lambda w: xadd(w, xsettle(w, [w.b], w.b))),
    ("crosswalk_row", lambda w: xadd(w, xnew(w, w.b, 2)), lambda w: xadd(w, dict(xnew(w, w.b, 2), outcome="same"))),
    ("crosswalk_row", lambda w: xadd(w, xnew(w, w.b, 2)), lambda w: xadd(w, dict(xnew(w, w.b, 2), note="x"))),
    ("crosswalk_row", lambda w: xadd(w, xstep(w.first, "kept", 1)),
     lambda w: xadd(w, xstep(w.first, "kept", 1, pexpr=xwords("other")))),
    ("crosswalk_row", lambda w: xadd(w, xgone(w.first, "missing")), lambda w: xadd(w, xgone(w.first, "retired"))),
], X)
plants([
    ("alias_changed", lambda w: w.x.alias_snapshot(),
     lambda w: xtamper(w, "_aliases", b'"pub"', b'"edited"').alias_snapshot()),
    ("alias_changed", lambda w: w.x.lookup("s", "one"),
     lambda w: xtamper(w, "_aliases", b'"pub"', b'"edited"').lookup("s", "one")),
    ("crosswalk_changed", lambda w: w.x.snapshot(),
     lambda w: xtamper(w, "_occ", b'"first_seen"', b'"edited"').snapshot()),
    ("crosswalk_changed", lambda w: w.x.snapshot(), lambda w: xtamper(w, "_occ", b'"new"', b'"same"').snapshot()),
], XOpen)
plants([
    ("crosswalk_order", lambda w: xadd(w, xstep(w.second, "kept", 2, "i")),
     lambda w: xadd(w, xstep(w.second, "kept", 2, "g"))),
    ("crosswalk_order", lambda w: xadd(w, xstep(w.second, "kept", 2, "i")),
     lambda w: xadd(w, xstep(w.first, "kept", 3, "g"))),
], XOrder)
plant("crosswalk_settle", lambda w: xadd(w, xsettle(w, [w.b, w.c], w.b)),
      lambda w: xadd(w, xsettle(w, [w.b, w.c], w.c)), XSettled)


# ---- the resolver (resolver): input, declared repeals, lineage that arrives late
def rp(address, **kw):
    return dict({"address": address, "on": "2021-07-01", "by": "act/2", "date_basis": "amending_act"}, **kw)


class R:
    """One act of three provisions (a, b, c) seen in version one, generation g1."""

    def __init__(self):
        self.reg = registry.Registry()
        self.w, self.v1, self.v2 = [self.reg.mint(k, "first_seen", "g1") for k in ("work", "expression", "expression")]
        self.x, self.tomb = crosswalk.Crosswalk(self.reg), tombstone.Tombstones()
        self.build("g1", ["a", "b", "c"], version=self.v1)

    def build(self, gen, addresses=(), relation=None, before=("b",), after=("d",), version=None, occs=None, **kw):
        version = version or self.v2
        edges = [] if not relation else [lineage.event(self.w, self.v1, self.v2, relation, before, after,
                                                       "2024-01-02", "publisher_marks", EV)]
        if occs is None:
            occs = [resolver.occurrence(hashed_key("node", [gen, i]), a, keys.pexpr_key(a + str(i)))
                    for i, a in enumerate(addresses)]
        return resolver.resolve(self.reg, self.x, lineage.Lineage(edges), self.tomb, gen, self.w, version, None,
                                occs, from_version=None if version == self.v1 else self.v1, observed_at=NOW, **kw)

    def stores(self):
        return self.reg.snapshot(), self.x.alias_snapshot(), self.x.snapshot(), self.tomb.snapshot()


class RLate(R):
    """Version two was first built holding only a; the publisher's mapping for b arrives afterwards."""

    def __init__(self, second=("a",)):
        super().__init__()
        self.build("g2", list(second))


class RTaken(RLate):
    """Version two was first built with a and d, so d already has a key of its own."""

    def __init__(self):
        super().__init__(("a", "d"))


one = lambda: resolver.occurrence(xnode(1), "a", xwords("a"))
plants([
    ("resolver_input", one, lambda: resolver.occurrence("node 1", "a", xwords("a"))),
    ("resolver_input", one, lambda: resolver.occurrence(xnode(1), "a", xnode(1))),
    ("resolver_input", one, lambda: resolver.occurrence(xnode(1), "", xwords("a"))),
    ("resolver_input", lambda: resolver.occurrence(xnode(1), "a", xwords("a"), "1"),
     lambda: resolver.occurrence(xnode(1), "a", xwords("a"), "")),
])
gone_c = lambda w: w.build("g2", ["a", "b"], repeals=[rp("c")])
plants([
    ("resolver_input", lambda w: w.build("g2", occs=[one()]), lambda w: w.build("g2", occs=[one(), one()])),
    ("resolver_repeal", gone_c, lambda w: w.build("g2", ["a", "b"], repeals=[rp("z")])),
    ("resolver_repeal", gone_c, lambda w: w.build("g2", ["a", "b"], repeals=[rp("c"), rp("c")])),
    ("resolver_repeal", gone_c, lambda w: w.build("g2", ["a", "b"], repeals=[rp("c", note="x")])),
    ("resolver_repeal", gone_c, lambda w: w.build("g2", ["a", "b"], repeals=["c"])),
    ("resolver_repeal", gone_c, lambda w: w.build("g2", ["a", "b", "c"], repeals=[rp("c")])),
    ("resolver_repeal", lambda w: w.build("g9", ["a", "b", "c"], version=w.v1),
     lambda w: w.build("g9", ["a", "b", "c"], version=w.v1, repeals=[rp("c")])),
    ("resolver_lineage", lambda w: w.build("g2", ["a", "c", "d"], "renumbered"),
     lambda w: w.build("g2", ["a", "c"], "renumbered")),
], R)
late = lambda w: w.build("g3", ["a", "b", "d"], "moved")
plants([
    ("resolver_lineage", late, lambda w: w.build("g3", ["a", "d", "d"], "moved")),
    ("resolver_lineage", late, lambda w: w.build("g3", ["a", "d", "e"], "split", ["b"], ["d", "e"])),
    ("resolver_lineage", late, lambda w: w.build("g3", ["a", "d"], "merged", ["b", "c"], ["d"])),
], RLate)
plant("resolver_lineage", lambda w: w.build("g3", ["a", "d"]), lambda w: w.build("g3", ["a", "d"], "renumbered"),
      RTaken)


# ---- the context check (context): a conclusion cites pairs of (provision key, expression key)
pair = lambda w: (w.c, xwords("x"))
seen = lambda w, subject=None, deps=(), current=None: context.review_pairs(
    w.r, subject or pair(w), list(deps), [pair(w)] if current is None else current)
plants([
    ("context_pair", seen, lambda w: seen(w, subject=(w.c,))),
    ("context_pair", seen, lambda w: seen(w, subject=(w.c, xnode(1)))),
    ("context_pair", lambda w: seen(w, deps=[pair(w)]), lambda w: seen(w, deps=[(w.c, "x")])),
    ("context_pair", seen, lambda w: seen(w, current=[(w.c, xwords("x"), 1)])),
], Reg)


# ---- tombstones: a stored row is never edited
class TombLog:
    def __init__(self):
        self.t = tombstone.Tombstones([tomb()])

    def stores(self):
        return self.t.snapshot()


class TombOpen:
    """The same log, for plants where the fault itself is a change made behind the interface."""

    def __init__(self):
        self.t = tombstone.Tombstones([tomb()])


def tomb_edit(w):
    w.t._rows[0] = w.t._rows[0].replace(b'"2021-01-01"', b'"2021-01-02"')   # a valid day, so only the key disagrees
    return w.t


later = lambda w: w.t.add(tomb(on="2021-01-02"))
plants([
    ("tombstone_changed", later, lambda w: w.t.add(dict(tomb(on="2021-01-02"), note="x"))),
    ("tombstone_changed", later, lambda w: w.t.add([tomb(on="2021-01-02")])),
    ("tombstone_changed", later, lambda w: w.t.add(dict(tomb(on="2021-01-02"), on="2021-01-03"))),
    ("tombstone_changed", lambda w: tombstone.Tombstones.from_blob(w.t.snapshot()),
     lambda w: tombstone.Tombstones.from_blob(w.t.snapshot()[:-1])),
], TombLog)
plant("tombstone_changed", lambda w: w.t.snapshot(), lambda w: tomb_edit(w).snapshot(), TombOpen)


# ---- the release manifest (manifest): its own form, and a release against the release before
def less(row, name):
    return {k: v for k, v in row.items() if k != name}


class Rel:
    """One act released twice: g1 (three provisions, an alias, an accepted renumbering, a withdrawn
    source), then g2 (art:2 renumbered, art:3 repealed). The plants hand over s1, s2, m1 and m2."""

    def __init__(self, work_first=True):
        self.reg = registry.Registry()
        kinds = ["work", "expression", "expression"] if work_first else ["expression", "expression", "work"]
        made = [self.reg.mint(k, "first_seen", "g1") for k in kinds]
        self.w, self.v1, self.v2 = made if work_first else (made[2], made[0], made[1])
        self.x, self.lin, self.tomb = crosswalk.Crosswalk(self.reg), lineage.Lineage(), tombstone.Tombstones()
        rows = self.see("g1", [("art:1", "one"), ("art:2", "two"), ("art:3", "three")], self.v1)
        self.x.add_alias(crosswalk.alias("publisher", "eli", "act/1/art/1", rows[0]["provision_key"], EV))
        self.lin.add(lineage.event(self.w, self.v1, self.v2, "renumbered", ["art:2"], ["art:2a"], "2021-07-01",
                                   "reader_confirmed", {"review": "fixture"}))
        self.tomb.add(tombstone.tombstone(H, "source", "2021-01-01", NOW, "publisher", "publisher_removed",
                                          None, False))
        self.s1 = self.live()
        self.m1 = manifest.build("g1", self.s1)
        self.see("g2", [("art:1", "one"), ("art:2a", "two")], self.v2, from_version=self.v1, repeals=[rp("art:3")])
        self.s2 = self.live()
        self.m2 = manifest.build("g2", self.s2, self.m1, self.s1)

    def see(self, gen, items, version, **kw):
        occs = [resolver.occurrence(hashed_key("node", ["tree-" + gen, i + 1]), a, hashed_key("pexpr", [words]))
                for i, (a, words) in enumerate(items)]
        return resolver.resolve(self.reg, self.x, self.lin, self.tomb, gen, self.w, version, None, occs,
                                observed_at=NOW, **kw)

    def live(self):
        return {"registry": self.reg.snapshot(), "aliases": self.x.alias_snapshot(),
                "occurrences": self.x.snapshot(), "lineage": self.lin.snapshot(),
                "tombstones": self.tomb.snapshot()}

    def stores(self):
        return dict(self.s1), dict(self.s2), dict(self.m1), dict(self.m2), self.live()


def rel(code, control, *faults):
    for fault in faults:
        plant(code, control, fault, Rel)


B1 = lambda w: manifest.build("g1", w.s1)                       # noqa: E731
B2 = lambda w: manifest.build("g2", w.s2, w.m1, w.s1)           # noqa: E731
C1 = lambda w: manifest.check(w.m1, w.s1)                       # noqa: E731
C2 = lambda w: manifest.check(w.m2, w.s2, w.m1, w.s1)           # noqa: E731

rel("manifest_stores", B1,
    lambda w: manifest.build("g1", less(w.s1, "lineage")),
    lambda w: manifest.build("g1", dict(w.s1, extra=b"")),
    lambda w: manifest.build("g1", dict(w.s1, aliases=w.s1["aliases"].decode())))
rel("manifest_no_resolver", lambda w: manifest.build("g1", w.s1, resolver_version=resolver.RESOLVER_VERSION),
    lambda w: manifest.build("g1", w.s1, resolver_version=None),
    lambda w: manifest.build("g1", w.s1, resolver_version=""))
rel("manifest_no_resolver", C1,
    lambda w: manifest.check(dict(w.m1, resolver_version=None), w.s1),
    lambda w: manifest.check(less(w.m1, "resolver_version"), w.s1))
rel("manifest_field", B1,
    lambda w: manifest.build("g1", w.s1, resolver_version="resolver/x"),
    lambda w: manifest.build("g1", w.s1, resolver_version=1),
    lambda w: manifest.build("has space", w.s1),
    lambda w: manifest.build(-1, w.s1))
rel("manifest_field", C1,
    lambda w: manifest.check(dict(w.m1, built_at=NOW), w.s1),
    lambda w: manifest.check(less(w.m1, "lineage_rows"), w.s1),
    lambda w: manifest.check(dict(w.m1, previous="not a key"), w.s1))
rel("manifest_version", C1,
    lambda w: manifest.check(dict(w.m1, unicode_version="14.0.0"), w.s1),
    lambda w: manifest.check(dict(w.m1, hash_encoding="glc-hash/0"), w.s1),
    lambda w: manifest.check(dict(w.m1, contract_version="identity/0"), w.s1))
rel("manifest_mismatch", C1,
    lambda w: manifest.check(dict(w.m1, lineage_rows=w.m1["lineage_rows"] + 1), w.s1),
    lambda w: manifest.check(dict(w.m1, occurrence_rows=True), w.s1),
    lambda w: manifest.check(dict(w.m1, alias_snapshot="0" * 64), w.s1))
rel("manifest_mismatch", C2, lambda w: manifest.check(w.m2, w.s2, w.m1, w.s2))
rel("manifest_key", C1,
    lambda w: manifest.check(dict(w.m1, generation="g7"), w.s1),
    lambda w: manifest.check(dict(w.m1, manifest_id=hashed_key("manifest", ["other"])), w.s1),
    lambda w: manifest.check(less(w.m1, "manifest_id"), w.s1))
rel("manifest_previous", C2,
    lambda w: manifest.check(w.m2, w.s2),
    lambda w: manifest.check(w.m2, w.s2, w.m1),
    lambda w: manifest.check(w.m1, w.s1, None, w.s1),
    lambda w: manifest.check(w.m1, w.s1, w.m1, w.s1),
    lambda w: manifest.check(w.m2, w.s2, manifest.build("g0", w.s1), w.s1))
rel("manifest_previous", B2, lambda w: manifest.build("g2", w.s2, "g1", w.s1))
rel("manifest_complete", lambda w: manifest.build("g1", w.s1, complete=manifest.populated(w.s1)),
    lambda w: manifest.build("g1", w.s1, complete="ab"),
    lambda w: manifest.build("g1", w.s1, complete=[("w",)]),
    lambda w: manifest.build("g1", w.s1, complete={"a": 1}))
rel("occurrences_rewritten", B2, lambda w: manifest.build("g2", dict(w.s2, occurrences=b""), w.m1, w.s1))
rel("aliases_removed", B2, lambda w: manifest.build("g2", dict(w.s2, aliases=b""), w.m1, w.s1))
rel("lineage_removed", B2, lambda w: manifest.build("g2", dict(w.s2, lineage=b""), w.m1, w.s1))
rel("retire_without_tombstone", B2,
    lambda w: manifest.build("g2", dict(w.s2, tombstones=w.s1["tombstones"]), w.m1, w.s1))
rel("retire_without_tombstone", lambda w: manifest.build("g2", w.s2),
    lambda w: manifest.build("g2", dict(w.s2, tombstones=b"")))
rel("registry_not_successor", B2, lambda w: manifest.build("g2", Rel(False).s1, w.m1, w.s1))
rel("registry_not_successor", lambda w: manifest.build("g3", w.s2, w.m2, w.s2),
    lambda w: manifest.build("g3", w.s1, w.m2, w.s2))


# ---- the release manifest: rules between the five stores of one release
class Acts:
    """Works and three versions, registered; nothing seen yet."""

    def __init__(self, works=2):
        self.reg, self.lin, self.ts = registry.Registry(), lineage.Lineage(), tombstone.Tombstones()
        self.cw, self.n = crosswalk.Crosswalk(self.reg), 0
        self.works = [self.reg.mint("work", "first_seen", "g1") for _ in range(works)]
        self.versions = [self.reg.mint("expression", "first_seen", "g1") for _ in range(3)]

    def see(self, work, version, *addresses):
        items = []
        for a in addresses:
            self.n += 1
            items.append(resolver.occurrence(hashed_key("node", [self.n]), a, hashed_key("pexpr", ["same words"])))
        return resolver.resolve(self.reg, self.cw, self.lin, self.ts, "g1", work, version, None, items,
                                observed_at=NOW)

    def edge(self, work, start, end, old="art:1", new="art:2"):
        return self.lin.add(lineage.event(work, start, end, "renumbered", [old], [new], "2020-01-01",
                                          "reader_confirmed", {"review": "fixture"}))

    def stores(self):
        return {"registry": self.reg.snapshot(), "aliases": self.cw.alias_snapshot(),
                "occurrences": self.cw.snapshot(), "lineage": self.lin.snapshot(), "tombstones": self.ts.snapshot()}


def one_expression(bad, by="occurrences"):
    w = Acts()
    (a, b), (x, y, z) = w.works, w.versions
    w.see(a, x, "art:1")
    w.see(b, x if bad and by == "occurrences" else y, "art:1")
    w.edge(a, y if bad and by == "edge" else x, z)
    return w.stores()


def one_provision(bad):
    w = Acts()
    w.see(w.works[0], w.versions[0], "art:1")
    w.see(w.works[1], w.versions[1], "art:1")
    stores = w.stores()
    first, second = [r["provision_key"] for r in w.cw.occurrences]
    if bad:
        stores["occurrences"] = stores["occurrences"].replace(second.encode(), first.encode())
    return stores


def no_circle(bad, three=False):
    w = Acts(1)
    (a,), (x, y, z) = w.works, w.versions
    w.see(a, x, "art:1")
    w.see(a, y, "art:2")
    w.edge(a, x, y)
    if three:
        w.edge(a, y, z, "art:2", "art:3")
    if bad:
        w.edge(*((a, z, x, "art:3", "art:1") if three else (a, y, x, "art:2", "art:1")))
    return w.stores()


def endpoints(bad, side="to"):
    w = Acts(1)
    (a,), (x, y, z) = w.works, w.versions
    w.see(a, x, "art:1")
    w.see(a, y, "art:2")
    w.edge(a, x, y, *({"to": ("art:1", "art:9"), "from": ("art:9", "art:2")}[side] if bad else ("art:1", "art:2")))
    return w.stores()


def repealed(bad, kind="provision"):
    reg = registry.Registry()
    key = reg.mint(kind, "first_seen", "g1")
    row = tombstone.tombstone(key, kind, "2026-01-01", NOW, "amending_act", "repealed", "Act-2", True)
    if not bad:
        reg.retire(key, row["tombstone_id"], "g2")
    stores = dict.fromkeys(manifest.STORES, b"")
    stores.update(registry=reg.snapshot(), tombstones=tombstone.Tombstones([row]).snapshot())
    return stores


class Pair:
    """The same steps taken twice: .good without the fault, .bad with it."""

    def __init__(self, steps, **kw):
        self.good, self.bad = steps(False, **kw), steps(True, **kw)

    def stores(self):
        return dict(self.good), dict(self.bad)


def sealed(stores, generation="g1"):
    """A manifest that describes `stores` exactly, made without build: only check can refuse it."""
    doc = dict(manifest.PINNED, resolver_version=manifest.RESOLVER_VERSION, generation=generation, previous=None)
    doc.update(registry.mark(stores["registry"]))
    for name, store in (("alias", "aliases"), ("occurrence", "occurrences"), ("lineage", "lineage"),
                        ("tombstone", "tombstones")):
        doc[name + "_snapshot"], doc[name + "_rows"] = sha256_hex(stores[store]), stores[store].count(b"\n")
    doc["manifest_id"] = manifest.manifest_key(doc)
    return doc


def two_ways(code, steps, declared=False, **kw):
    """Two plants: the release is refused when built, and when a manifest sealed by hand is checked."""
    def more(stores):
        return {"complete": manifest.populated(stores)} if declared else {}

    def world():
        return Pair(steps, **kw)

    plant(code, lambda w: manifest.build("g1", w.good, **more(w.good)),
          lambda w: manifest.build("g1", w.bad, **more(w.bad)), world)
    plant(code, lambda w: manifest.check(sealed(w.good), w.good, **more(w.good)),
          lambda w: manifest.check(sealed(w.bad), w.bad, **more(w.bad)), world)


two_ways("expression_two_works", one_expression)
two_ways("expression_two_works", one_expression, by="edge")
two_ways("provision_two_works", one_provision)
two_ways("lineage_cycle", no_circle)
two_ways("lineage_cycle", no_circle, three=True)
two_ways("lineage_endpoint_absent", endpoints, declared=True)
two_ways("lineage_endpoint_absent", endpoints, declared=True, side="from")
for kind_ in ("provision", "work", "expression"):
    two_ways("repeal_not_retired", repealed, kind=kind_)



# ---- the tests
def test_source_codes_are_found():
    codes = source_codes()
    assert len(codes) > 100, len(codes)
    for known in ("key_reused", "span_utf8_boundary", "no_components", "lineage_cycle", "aliases_removed"):
        assert known in codes, known


def test_every_code_has_a_plant():
    codes = set(source_codes())
    assert sorted(set(PLANTS) - codes) == [], "plants for codes the source does not raise"
    assert sorted(codes - set(PLANTS)) == [], "codes the source raises that have no plant"


CASES = [(code_, i_) for code_ in sorted(PLANTS) for i_ in range(len(PLANTS[code_]))]


@pytest.mark.parametrize("code,i", CASES, ids=[f"{c}-{i}" for c, i in CASES])
def test_planted_fault_is_rejected(code, i):
    control, fault, world = PLANTS[code][i]
    raised, unchanged = run(control, fault, world)
    assert raised == code
    assert unchanged, "the refusal changed a store"
