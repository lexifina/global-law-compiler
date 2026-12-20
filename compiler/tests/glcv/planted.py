"""Planted faults (decision: check 7). Each fault is a named mutation of a clean bundle and the
check that must reject it. The suite passes only when every planted fault is rejected by its
named check (other checks may fail too) and the clean bundle passes every check."""
import hashlib
from .checks import segs

FAULTS = []

def fault(check, note, base=None):
    def deco(f):
        f.base = base
        FAULTS.append((f.__name__, check, note, f))
        return f
    return deco

# ---- helpers ----
def nodes(b, kind=None, label=None, work=None):
    tids = None
    if work:
        rend = {r["rendition_id"] for r in b.rows("rendition") if r["work"] == work}
        tids = {t["tree_id"] for t in b.rows("tree") if t["rendition"] in rend}
    return [n for n in b.rows("node") if (kind is None or n["kind"] == kind)
            and (label is None or n.get("label_raw") == label) and (tids is None or n["tree_id"] in tids)]

def one(b, kind, label=None, work="w:ee/seadus-1"):
    return nodes(b, kind, label, work)[0]

def children(b, n):
    return sorted((c for c in b.rows("node") if c.get("parent_key") == n["node_key"]), key=lambda c: c["ord"])

def tree_of_work(b, work):
    rend = {r["rendition_id"] for r in b.rows("rendition") if r["work"] == work}
    return [t for t in b.rows("tree") if t["rendition"] in rend][0]

def text_row(b, method):
    return [t for t in b.rows("text") if t["method"] == method][0]

def seg_of(n, i=0):
    return n["segments"][i]

def est_text(b):
    return seg_of(one(b, "instrument"))[0]

def put_blob(b, old, data):
    """Replace a blob's bytes while keeping its registered name (a hash mismatch)."""
    b.blobs[old] = data

# ---- check 1: inventory and provenance ----
@fault("C01_source_hash", "a byte of a source file changed")
def flip_source_byte(b):
    s = b.rows("source")[0]; d = bytearray(b.blobs[s["source_sha256"]]); d[3] ^= 1
    put_blob(b, s["source_sha256"], bytes(d))

@fault("C01_source_hash", "stated byte size wrong")
def wrong_size(b):
    b.rows("source")[0]["bytes"] += 1

@fault("C01_source_hash", "source bytes missing")
def missing_source_blob(b):
    del b.blobs[b.rows("source")[1]["source_sha256"]]

@fault("C01_text_hash", "extracted text changed after hashing")
def flip_text_byte(b):
    h = est_text(b); d = bytearray(b.blobs[h]); d[0] ^= 1; put_blob(b, h, bytes(d))

@fault("C01_text_hash", "text not NFC")
def text_not_nfc(b):
    import unicodedata
    t = b.rows("text")[0]; d = unicodedata.normalize("NFD", b.blobs[t["text_sha256"]].decode()).encode()
    h = hashlib.sha256(d).hexdigest(); b.blobs[h] = d; _rename_text(b, t["text_sha256"], h)

@fault("C01_text_hash", "text with CR line ends")
def text_crlf(b):
    t = b.rows("text")[0]; d = b.blobs[t["text_sha256"]].replace(b"\n", b"\r\n")
    h = hashlib.sha256(d).hexdigest(); b.blobs[h] = d; _rename_text(b, t["text_sha256"], h)

@fault("C01_text_hash", "text cites the acquisition of another source")
def text_wrong_acquisition(b):
    t0, t1 = b.rows("text")[0], b.rows("text")[1]; t0["acquisition"] = t1["acquisition"]

@fault("C01_replay_source", "as_received text does not replay from its source")
def as_received_not_replay(b):
    t = [x for x in b.rows("text") if x["method"] == "as_received" and not x.get("form_of")][0]
    t["source_sha256"] = b.rows("source")[1]["source_sha256"]
    t["acquisition"] = [a for a in b.rows("acquisition") if a["source_sha256"] == t["source_sha256"]][0]["acquisition_id"]

@fault("C01_acquisition", "source without acquisition record")
def drop_acquisition(b):
    s = b.rows("source")[0]["source_sha256"]
    b.tables["acquisition"] = [a for a in b.rows("acquisition") if a["source_sha256"] != s]

@fault("C01_acquisition", "acquisition without any retrieval detail")
def no_retrieval(b):
    a = b.rows("acquisition")[0]; a.pop("retrieved_from"); a.pop("retrieved_at", None)

@fault("C01_acquisition", "unknown licence in a bundle marked releasable")
def unknown_licence_releasable(b):
    b.rows("acquisition")[0]["licence"] = "unknown"; b.manifest["releasable"] = True

@fault("C01_replacement", "replaces without a replacement kind")
def replaces_without_kind(b):
    [s for s in b.rows("source") if s.get("replaces")][0].pop("replacement_kind")

@fault("C01_replacement", "replaces a source not held")
def replaces_unknown(b):
    [s for s in b.rows("source") if s.get("replaces")][0]["replaces"] = "0" * 64

@fault("C01_replacement", "withdrawal without date and reason (no tombstone)")
def withdrawn_no_tombstone(b):
    b.rows("source")[2]["withdrawn"] = True

@fault("C01_inventory", "inventory file with no text and no not-read row")
def inventory_unread(b):
    s = b.rows("source")[3]["source_sha256"]
    b.tables["text"] = [t for t in b.rows("text") if t["source_sha256"] != s]

@fault("C01_inventory", "inventory lists a file never registered")
def inventory_unregistered(b):
    b.manifest["inventory"].append("f" * 64)

def _rename_text(b, old, new):
    for t in b.rows("text"):
        if t["text_sha256"] == old:
            t["text_sha256"] = new
    for n in b.rows("node"):
        for s in n["segments"]:
            if s[0] == old:
                s[0] = new
    for tab in ("reference", "party", "notread"):
        for r in b.rows(tab):
            for f in ("span", "name_span"):
                if r.get(f) and r[f][0] == old:
                    r[f][0] = new

# ---- check 2: schema and closed kinds ----
@fault("C02_enums", "kind outside the 31 kinds")
def bad_kind(b):
    one(b, "point")["kind"] = "item"

for _f, _bad in (("ord_source", "guess"), ("label_source", "invented"), ("basis", "model"),
                 ("state_printed", "deleted"), ("quality", "good")):
    def _mk(f=_f, v=_bad):
        def m(b):
            one(b, "paragraph", "(2)")[f] = v
        m.__name__ = "bad_enum_node_" + f
        return m
    fault("C02_enums", "node.%s outside its list" % _f)(_mk())

for _t, _f, _bad in (("text", "method", "ocr"), ("acquisition", "authority", "blog"),
                     ("decision", "held_form", "pdf"), ("reference", "temporal_mode", "dynamic"),
                     ("opinion", "opinion_type", "minority"), ("party", "role", "plaintiff_x"),
                     ("acquisition", "robots_state", "ignored"), ("reference", "role", "mention")):
    def _mk(t=_t, f=_f, v=_bad):
        def m(b):
            b.rows(t)[0][f] = v
        m.__name__ = "bad_enum_%s_%s" % (t, f)
        return m
    fault("C02_enums", "%s.%s outside its list" % (_t, _f))(_mk())

@fault("C02_enums", "segment role outside its list")
def bad_role(b):
    seg_of(one(b, "paragraph", "(1)"))[3] = "middle"

@fault("C02_required", "node without content_key")
def missing_content_key(b):
    one(b, "point").pop("content_key")

@fault("C02_required", "tree without first_run")
def missing_first_run(b):
    b.rows("tree")[0].pop("first_run")

@fault("C02_required", "acquisition without licence field")
def missing_licence(b):
    b.rows("acquisition")[0].pop("licence")

@fault("C02_conditional", "counted label carrying printed text without a source")
def label_without_source(b):
    one(b, "point")["label_source"] = None

@fault("C02_conditional", "imported tree without import_ref")
def imported_no_ref(b):
    [t for t in b.rows("tree") if t["origin"] == "imported"][0].pop("import_ref")

@fault("C02_conditional", "paged text without confidence on page reading")
def page_reading_no_confidence(b):
    text_row(b, "text_layer")["method"] = "page_reading"

@fault("C02_conditional", "paged text without page map")
def no_page_map(b):
    text_row(b, "text_layer").pop("page_map")

@fault("C02_conditional", "static reference without date")
def static_no_date(b):
    [r for r in b.rows("reference") if r["temporal_mode"] == "static"][0].pop("static_date")

@fault("C02_conditional", "unparsed node without a reason")
def unparsed_no_reason(b):
    one(b, "point", "2)")["kind"] = "unparsed"

@fault("C02_content_model", "leaf with a child")
def leaf_with_child(b):
    p = one(b, "provision", "§ 1."); h = children(b, p)[0]; para = children(b, p)[2]
    para["parent_key"] = h["node_key"]; para["ord"] = 1

@fault("C02_content_model", "opaque node with a child")
def opaque_with_child(b):
    one(b, "paragraph", "(1)")["kind"] = "formula"

@fault("C02_content_model", "container with its own words")
def container_own_words(b):
    one(b, "instrument")["kind"] = "division"
    h = children(b, one(b, "division"))[0]
    b.tables["node"].remove(h)
    for c in children(b, one(b, "division")):
        c["ord"] -= 1

@fault("C02_content_model", "decision kind inside a legislation tree")
def decision_kind_in_act(b):
    one(b, "heading", work="w:ee/teadaanne")["kind"] = "party"

@fault("C02_roles", "lead_in placed after the first child")
def lead_in_after_child(b):
    n = one(b, "paragraph", "(1)"); n["segments"][1][3] = "lead_in"

@fault("C02_roles", "role on a node without children")
def role_on_leaf(b):
    seg_of(one(b, "paragraph", "(2)"))[3] = "closing"

# ---- check 3: byte replay and counts ----
@fault("C03_spans", "span past the end of the text")
def span_past_end(b):
    n = one(b, "instrument"); n["segments"][0][2] += 5

@fault("C03_spans", "span ends inside a multi-byte character")
def span_mid_char(b):
    n = one(b, "heading", work="w:ee/seadus-1")   # "Näidisseadus": ä is two bytes
    n["segments"][0][2] = n["segments"][0][1] + 2

@fault("C03_spans", "segment names an unknown text")
def span_unknown_text(b):
    seg_of(one(b, "point"))[0] = "e" * 64

@fault("C03_inside_parent", "child lies outside its parent")
def child_outside_parent(b):
    pt = one(b, "point", "1)")
    n = nodes(b, "heading", work="w:ee/seadus-1")[-1]
    pt["segments"][0][1], pt["segments"][0][2] = n["segments"][0][1], n["segments"][0][2]

@fault("C03_sibling_overlap", "two siblings overlap")
def sibling_overlap(b):
    p1, p2 = one(b, "point", "1)"), one(b, "point", "2)")
    p1["segments"][0][2] = p2["segments"][0][1] + 3

@fault("C03_ord", "gap in sibling ord")
def ord_gap(b):
    children(b, one(b, "provision", "§ 1."))[2]["ord"] = 5

@fault("C03_ord", "two siblings with one ord")
def ord_dup(b):
    ch = children(b, one(b, "provision", "§ 1.")); ch[2]["ord"] = ch[1]["ord"]

@fault("C03_ord", "file_order siblings against byte order")
def file_order_swapped(b):
    ch = children(b, one(b, "decision", work="w:ee-rk/3-2-1-5-24"))
    ch[1]["ord"], ch[2]["ord"] = ch[2]["ord"], ch[1]["ord"]

@fault("C03_replay", "words in a node's extent assigned to no node (unclassified interval)")
def words_dropped(b):
    p = one(b, "paragraph", "(1)"); p["segments"][0][2] = p["segments"][0][1] + 10

@fault("C03_replay", "root does not cover the whole text")
def root_short(b):
    t = tree_of_work(b, "w:ee/maarus-1"); r = [n for n in b.rows("node") if n["node_key"] == t["root_key"]][0]
    ch = children(b, r); r["segments"][0][2] = ch[0]["segments"][0][2]
    b.tables["node"].remove(ch[1])

@fault("C03_counts", "parsed count differs from the stated count")
def count_off(b):
    b.tables["node"].remove(one(b, "point", "2)"))
    one(b, "paragraph", "(1)")  # closing words remain own words

@fault("C03_counts", "stated count row wrong")
def stated_wrong(b):
    b.rows("stated_count")[0]["count"] += 1

# ---- check 4: identifiers, tree integrity ----
@fault("C04_unique", "two nodes share a node_key")
def dup_node_key(b):
    a, c = one(b, "point", "1)"), one(b, "point", "2)"); c["node_key"] = a["node_key"]

@fault("C04_unique", "two trees share a tree_id")
def dup_tree_id(b):
    t = b.rows("tree"); t[2]["tree_id"] = t[1]["tree_id"]

@fault("C04_unique", "two decision rows share a decision_id")
def dup_decision(b):
    b.tables["decision"].append(dict(b.rows("decision")[0]))

@fault("C04_tree", "parent link to no node")
def broken_parent(b):
    one(b, "point", "1)")["parent_key"] = "n:" + "0" * 64

@fault("C04_tree", "cycle in parent links")
def parent_cycle(b):
    p = one(b, "paragraph", "(1)"); c = one(b, "point", "1)"); p["parent_key"] = c["node_key"]

@fault("C04_tree", "two roots in one tree")
def two_roots(b):
    one(b, "provision", "§ 2.").pop("parent_key")

@fault("C04_tree", "provision root of a tree (root kind)")
def wrong_root_kind(b):
    t = tree_of_work(b, "w:ee/maarus-2"); r = [n for n in b.rows("node") if n["node_key"] == t["root_key"]][0]
    r["kind"] = "provision"

@fault("C04_keys", "content_key changed without a change of words")
def content_key_changed(b):
    one(b, "point", "1)")["content_key"] = "c:" + "1" * 64

@fault("C04_keys", "subtree_key kept after a child's words changed")
def subtree_stale(b):
    pt = one(b, "point", "1)"); par = one(b, "paragraph", "(1)")
    pt["content_key"] = "c:" + hashlib.sha256(b"x").hexdigest()
    pt["subtree_key"] = "s:" + hashlib.sha256(b"y").hexdigest()

@fault("C04_keys", "node_key not from tree and ord path")
def node_key_random(b):
    n = one(b, "heading", work="w:ee/maarus-3"); old = n["node_key"]; new = "n:" + "2" * 64
    for x in b.rows("node"):
        if x["node_key"] == old:
            x["node_key"] = new

@fault("C04_keys", "tree build spec carries a run time")
def tree_id_timestamp(b):
    b.rows("tree")[0]["build_spec"]["timestamp"] = "2026-12-15T10:00:00Z"

@fault("C04_keys", "identical own words under two content keys")
def same_words_two_keys(b):
    n = nodes(b, "provision", work="w:ee/maarus-4")[0]; n["content_key"] = "c:" + "3" * 64

# ---- check 5: references resolved or explained ----
def ref(b, rid):
    return [r for r in b.rows("reference") if r.get("ref_id") == rid][0]

@fault("C05_references", "not_found without explanation or candidates")
def ref_unexplained(b):
    r = ref(b, "ref-1"); r["resolution"] = "not_found"; r.pop("explanation", None); r.pop("candidates", None)

@fault("C05_references", "from_key names no node")
def ref_from_missing(b):
    ref(b, "ref-1")["from_key"] = "n:" + "0" * 64

@fault("C05_references", "span outside the citing node")
def ref_span_outside(b):
    r = ref(b, "ref-1"); r["span"] = [r["span"][0], 0, 5]

@fault("C05_references", "resolved without a target")
def ref_resolved_no_target(b):
    ref(b, "ref-1")["resolution"] = "resolved"

@fault("C05_references", "coverage gap marked as a fault")
def ref_not_held_fault(b):
    ref(b, "ref-1")["fault"] = True

# ---- check 6: inferred parts and gaps marked ----
@fault("C06_marked", "reader-made node without a confirmed overlay")
def reader_made_unconfirmed(b):
    one(b, "point", "2)")["basis"] = "reader_made"

@fault("C06_marked", "print-derived words marked ok")
def print_marked_ok(b):
    nodes(b, "provision", work="w:ee/maarus-77")[0]["quality"] = "ok"

@fault("C06_marked", "counted label carries printed text")
def counted_with_raw(b):
    one(b, "point", "1)")["label_source"] = "counted"

@fault("C06_labels", "label not in the node's bytes")
def label_invented(b):
    one(b, "point", "1)")["label_raw"] = "3)"

@fault("C06_labels", "file-name label not in the file path")
def label_file_name(b):
    n = one(b, "point", "2)"); n["label_source"] = "file_name"; n["label_raw"] = "lisa-9"

# ---- check 8: act-level index reconciliation ----
def iact(b, act):
    return [r for r in b.rows("index_act") if r["act"] == act][0]

@fault("C08_index", "indexed act lost without explanation")
def act_lost(b):
    iact(b, "ee/seadus-1")["instrument_id"] = "w:ee/kadunud"

@fault("C08_index", "provisions lost against the index")
def provisions_lost(b):
    iact(b, "ee/seadus-1")["provisions"] = 5

# ---- court checks ----
def dec(b):
    return b.rows("decision")[0]

@fault("K01_decision", "decision_id without its court prefix")
def decision_prefix(b):
    dec(b)["decision_id"] = "ee-xx/3-2-1-5-24"

@fault("K01_decision", "metadata_only with a body")
def metadata_with_body(b):
    dec(b)["held_form"] = "metadata_only"

@fault("K02_operative", "two operative parts")
def two_operative(b):
    nodes(b, "reasoning", work="w:ee-rk/3-2-1-5-24")[0]["kind"] = "operative_part"

@fault("K03_parties", "party outside the header")
def party_outside_header(b):
    p = nodes(b, "party", work="w:ee-rk/3-2-1-5-24")[0]
    p["parent_key"] = nodes(b, "reasoning", work="w:ee-rk/3-2-1-5-24")[0]["node_key"]

@fault("K03_parties", "party name altered")
def party_name_altered(b):
    b.rows("party")[0]["name_raw"] = "AS NÄIDIS"

@fault("K03_parties", "party linked to a person id")
def party_linked(b):
    b.rows("party")[1]["person_id"] = "p:000001"

@fault("K03_parties", "party node without a party row")
def party_row_missing(b):
    del b.tables["party"][1]

@fault("K04_opinions", "opinion node without an opinion row")
def opinion_row_missing(b):
    b.tables["opinion"].clear()

@fault("K05_official_ids", "ECLI not in the held bytes (constructed)")
def ecli_constructed(b):
    dec(b)["official_ids"] = [["ecli", "ECLI:EE:RK:2024:3.2.1.5.25"]]

@fault("K05_official_ids", "ECLI of the wrong form")
def ecli_bad_form(b):
    dec(b)["official_ids"] = [["ecli", "ecli:ee:rk:2024"]]

@fault("K06_decision_citations", "cited_as not in the list")
def cited_as_bad(b):
    ref(b, "ref-d1")["cited_as"] = "url"

@fault("K06_decision_citations", "parallel_of points to itself")
def parallel_self(b):
    ref(b, "ref-d2")["parallel_of"] = "ref-d2"

@fault("K01_decision", "decision tree whose decision row is gone (FLAG-20108)")
def decision_row_missing(b):
    b.tables["decision"].clear()

@fault("K01_decision", "two decision rows for one decision tree")
def decision_row_twice(b):
    d = dict(dec(b)); d["decision_id"] = "ee-rk/3-2-1-5-24b"; b.tables["decision"].append(d)

@fault("K03_parties", "name_span ends inside a UTF-8 character, name_raw absent (FLAG-20109)")
def party_span_cut(b):
    from .checks import Index
    p = b.rows("party")[0]; p.pop("name_raw", None)
    t, s, e = p["name_span"]; raw = Index(b).text_bytes(t)
    p["name_span"] = [t, s, next(i for i in range(s + 1, e) if raw[i] & 192 == 128)]

@fault("K06_decision_citations", "parallel forms point at each other (FLAG-20110)")
def parallel_cycle(b):
    ref(b, "ref-d1")["parallel_of"] = "ref-d2"

@fault("K06_decision_citations", "decision citation resolved to an act, not a held decision (FLAG-20110)")
def decision_cite_to_act(b):
    for rid in ("ref-d1", "ref-d2"):
        r = ref(b, rid); r.pop("explanation", None)
        r.update(resolution="resolved", target_instrument="w:ee/seadus-1")

@fault("C05_references", "static reference dated 2025-02-29 (FLAG-20111)")
def ref_impossible_date(b):
    ref(b, "ref-2")["static_date"] = "2025-02-29"

@fault("C05_references", "self reference naming another work (FLAG-20111)")
def ref_self_other_work(b):
    ref(b, "ref-2")["target_instrument"] = "w:ee/teadaanne"

@fault("C05_references", "empty citation span (FLAG-20111)")
def ref_empty_span(b):
    r = ref(b, "ref-2"); r["span"] = [r["span"][0], r["span"][1], r["span"][1]]

@fault("K05_official_ids", "id not in held bytes, backed only by a from-markup flag (FLAG-20112)")
def ecli_flag_only(b):
    dec(b).update(official_ids=[["ecli", "ECLI:EE:RK:2025:99999"]], official_ids_from_markup=True)

# ---- FLAG-20113..20117, FLAG-10120..10121: reference and decision-identity holes ----
@fault("K05_official_ids", "official ECLI cut to a prefix of the printed one (FLAG-20113)")
def ecli_prefix(b):
    d = dec(b); d["official_ids"][0][1] = d["official_ids"][0][1][:-1]

@fault("K05_official_ids", "official id is an ECLI only cited in the reasoning (FLAG-20113)")
def ecli_cited_only(b):
    dec(b)["official_ids"][0][1] = "ECLI:EE:RK:2019:3.2.1.1.19"

@fault("C05_references", "resolved act citation with only a phantom target_decision (FLAG-20114)")
def ref_phantom_decision(b):
    ref(b, "ref-1").update(resolution="resolved", target_instrument=None, target_decision="missing-id")

@fault("K06_decision_citations", "2019 ECLI and docket resolved to the 2024 decision (FLAG-20114)")
def decision_cite_misdirect(b):
    for rid in ("ref-d1", "ref-d2"):
        r = ref(b, rid); r.pop("explanation", None)
        r.update(resolution="resolved", target_decision=dec(b)["decision_id"])

@fault("C05_references", "resolved target_instrument is a node key (FLAG-10120)")
def ref_target_occurrence(b):
    ref(b, "ref-1").update(resolution="resolved", target_instrument=b.rows("node")[0]["node_key"], explanation=None)

@fault("C05_references", "ambiguous reference naming a specific work (FLAG-10120)")
def ref_ambiguous_target(b):
    ref(b, "ref-1").update(resolution="ambiguous", target_instrument="w:ee/seadus-1", explanation="multiple candidates")

@fault("C05_references", "span with a fourth coordinate (FLAG-10121)")
def ref_extra_coord(b):
    r = ref(b, "ref-1"); r["span"] = list(r["span"]) + [9000]

@fault("C05_references", "not_found explained by white space only (FLAG-10121)")
def ref_blank_reason(b):
    ref(b, "ref-1").update(resolution="not_found", explanation="  ")

@fault("C05_references", "ambulatory reference carrying a static_date (FLAG-10121)")
def ref_time_conflict(b):
    ref(b, "ref-1").update(temporal_mode="ambulatory", static_date="2022-02-02")

@fault("K06_decision_citations", "parallel form without cited_as and parallel_of to an absent row (FLAG-20115)")
def parallel_untyped(b):
    r = ref(b, "ref-d2"); r.pop("cited_as"); r["parallel_of"] = "absent"

@fault("K06_decision_citations", "parallel form overlapping its first form (FLAG-20115)")
def parallel_overlap(b):
    a, r = ref(b, "ref-d1"), ref(b, "ref-d2"); r["span"] = [a["span"][0], a["span"][1] + 1, a["span"][2]]

@fault("K06_decision_citations", "first form's ref_id shared by another row (FLAG-20115)")
def parallel_ambiguous_anchor(b):
    ref(b, "ref-1")["ref_id"] = "ref-d1"

@fault("K06_decision_citations", "pinpoint_raw naming a text that is not held (FLAG-20116)")
def pinpoint_missing_text(b):
    ref(b, "ref-d2")["pinpoint_raw"] = ["missing-text", 0, 1]

@fault("K06_decision_citations", "not_held citations naming a held target_decision (FLAG-20116)")
def not_held_with_target(b):
    for rid in ("ref-d1", "ref-d2"):
        ref(b, rid)["target_decision"] = dec(b)["decision_id"]

@fault("K06_decision_citations", "parallel span of one coordinate (FLAG-20117)")
def parallel_short_span(b):
    r = ref(b, "ref-d2"); r["span"] = r["span"][:1]

# ---- FLAG-40107/40108/40109: opinion and party cardinality, raw evidence, UTC retrieval ----
def _other_text(b, own):
    return next(x["text_sha256"] for x in b.rows("text") if x["text_sha256"] != own)

@fault("K04_opinions", "second contradictory opinion row for one opinion node (FLAG-40107)")
def opinion_dup_row(b):
    b.tables["opinion"].append(dict(b.rows("opinion")[0], opinion_type="majority"))

@fault("K03_parties", "second party row with a conflicting role for one party node (FLAG-40107)")
def party_dup_row(b):
    b.tables["party"].append(dict(b.rows("party")[0], role="state"))

@fault("K04_opinions", "opinion_type not in the list")
def opinion_type_bad(b):
    b.rows("opinion")[0]["opinion_type"] = "separate"

@fault("K03_parties", "party role not in the list")
def party_role_bad(b):
    b.rows("party")[0]["role"] = "plaintiff_ish"

@fault("K04_opinions", "author_raw at byte 0 of an unrelated text (FLAG-40108)")
def opinion_author_foreign(b):
    own = b.rows("party")[0]["name_span"][0]
    b.rows("opinion")[0]["author_raw"] = [_other_text(b, own), 0, 1]

@fault("K04_opinions", "joined_scope_raw at byte 0 of an unrelated text (FLAG-40108)")
def opinion_joined_foreign(b):
    own = b.rows("party")[0]["name_span"][0]
    b.rows("opinion")[0]["joined_scope_raw"] = [_other_text(b, own), 0, 1]

@fault("K04_opinions", "type_raw in the decision text but outside the opinion (FLAG-40108)")
def opinion_type_raw_outside(b):
    t, s, e = b.rows("party")[0]["name_span"]
    b.rows("opinion")[0]["type_raw"] = [t, s, e]

@fault("K03_parties", "role_raw at byte 0 of an unrelated text (FLAG-40108)")
def party_role_raw_foreign(b):
    own = b.rows("party")[0]["name_span"][0]
    b.rows("party")[0]["role_raw"] = [_other_text(b, own), 0, 1]

@fault("C01_acquisition", "retrieved_at on 29 February of a common year (FLAG-40109)")
def retrieved_feb29(b):
    b.rows("acquisition")[0]["retrieved_at"] = "2025-02-29T00:00:00Z"

@fault("C01_acquisition", "retrieved_at with hour 24 and minute 99 (FLAG-40109)")
def retrieved_bad_clock(b):
    b.rows("acquisition")[0]["retrieved_at"] = "2025-01-01T24:99:00Z"

@fault("C01_acquisition", "retrieved_at as an era string, not a UTC instant (FLAG-40109)")
def retrieved_era(b):
    b.rows("acquisition")[0]["retrieved_at"] = "令和六年"

@fault("C01_acquisition", "retrieved_at with an offset, not UTC")
def retrieved_offset(b):
    b.rows("acquisition")[0]["retrieved_at"] = "2026-12-15T00:00:00+01:00"

def _ref(b, rid):
    return next(r for r in b.rows("reference") if r.get("ref_id") == rid)

@fault("K06_decision_citations", "docket citation relabelled as ECLI without an ECLI in its span (FLAG-20120)")
def citation_ecli_relabel(b):
    _ref(b, "ref-d2")["cited_as"] = "ecli"

@fault("C05_references", "ref_id given as a list, not a string (FLAG-20121)")
def ref_id_list(b):
    r = _ref(b, "ref-d2"); r["ref_id"] = ["ref-d2"]

@fault("K06_decision_citations", "signal_raw at byte 0 of an unrelated text (FLAG-40113)")
def signal_raw_foreign(b):
    r = _ref(b, "ref-d1")
    r["signal_raw"] = [_other_text(b, r["span"][0]), 0, 1]

@fault("K06_decision_citations", "signal_raw an empty span of the citing text (FLAG-40113)")
def signal_raw_empty(b):
    r = _ref(b, "ref-d1")
    r["signal_raw"] = [r["span"][0], r["span"][1], r["span"][1]]

@fault("K03_parties", "party.docket names no docket row of its decision (FLAG-40114)")
def party_alien_docket(b):
    b.rows("party")[0]["docket"] = "unlisted-case"

@fault("K03_parties", "normalised role without role_raw evidence (FLAG-40115)")
def party_role_no_raw(b):
    b.rows("party")[0].pop("role_raw", None)

def _docket_row(b):
    """A valid lead docket row on the fixture decision: the printed 3.2.1.5.24 in its ECLI heading."""
    if b.tables.get("docket"):
        return b.tables["docket"][0]
    d = b.rows("decision")[0]
    t = [x for x in b.rows("text") if b.blobs[x["text_sha256"]].startswith(b"ECLI:EE:RK:2024")][0]["text_sha256"]
    raw = b.blobs[t]; s = raw.index(b"3.2.1.5.24")
    row = dict(decision=d["decision_id"], role="lead", number_norm="3-2-1-5-24", number_raw=[t, s, s + 10])
    b.tables.setdefault("docket", []).append(row)
    return row

@fault("K07_dockets", "docket row without number_raw (FLAG-40125)")
def docket_no_raw(b):
    _docket_row(b).pop("number_raw")

@fault("K07_dockets", "docket number_raw an empty span (FLAG-40125)")
def docket_empty_raw(b):
    r = _docket_row(b); r["number_raw"][2] = r["number_raw"][1]

@fault("K07_dockets", "docket number_raw in another text than the owning decision's (FLAG-40125)")
def docket_foreign_raw(b):
    r = _docket_row(b); r["number_raw"] = [_other_text(b, r["number_raw"][0]), 0, 1]

@fault("K07_dockets", "docket role appellant (Table 21 allows lead or joined; FLAG-40125)")
def docket_role_party(b):
    _docket_row(b)["role"] = "appellant"

@fault("K07_dockets", "docket row without role (FLAG-40125)")
def docket_no_role(b):
    _docket_row(b).pop("role")

@fault("K07_dockets", "docket row of a decision that is not held")
def docket_no_decision(b):
    _docket_row(b)["decision"] = "ee-rk/absent"

def _layer_len(b):
    t = text_row(b, "text_layer")
    return t, len(b.blobs[t["text_sha256"]])

@fault("C02_conditional", "page_map entry ordered as start, end, page (Table 2 is page, start, end)")
def page_map_order(b):
    t, n = _layer_len(b); t["page_map"] = [[0, n, 1]]

@fault("C02_conditional", "page_map stops short of the text length")
def page_map_short(b):
    t, n = _layer_len(b); t["page_map"] = [[1, 0, n - 1]]

@fault("C02_conditional", "page_map with a gap between pages")
def page_map_gap(b):
    t, n = _layer_len(b); t["page_map"] = [[1, 0, 2], [2, 3, n]]

@fault("C02_conditional", "page_map page number repeated")
def page_map_repeat(b):
    t, n = _layer_len(b); t["page_map"] = [[1, 0, 2], [1, 2, n]]

@fault("C02_conditional", "page_map with a boolean page number")
def page_map_bool(b):
    t, n = _layer_len(b); t["page_map"] = [[True, 0, n]]

@fault("K03_parties", "role_raw borrowed from another party's node")
def party_role_borrowed(b):
    a, z = b.rows("party")[:2]; a["role_raw"] = list(z["role_raw"])

@fault("K03_parties", "role_raw is the party's own name")
def party_role_is_name(b):
    a = b.rows("party")[0]; a["role_raw"] = list(a["name_span"])

@fault("C05_references", "not_held names a held work")
def not_held_but_held(b):
    _ref(b, "ref-1")["target_instrument"] = "w:ee/seadus-1"

@fault("C05_references", "not_found in a work that is not held")
def not_found_unheld(b):
    _ref(b, "ref-1").update(resolution="not_found", target_instrument="w:ee/other",
                            target_path="#par:49", explanation="part absent")

@fault("C05_references", "withdrawn names a work without a tombstone")
def withdrawn_live_work(b):
    _ref(b, "ref-1").update(resolution="withdrawn", target_instrument="w:ee/seadus-1")

@fault("C05_references", "range_end not a canonical address path")
def range_end_bad(b):
    _ref(b, "ref-1").update(target_path="#par:49", range_end="o:wrong")

@fault("C05_references", "self endpoint not a labelled part of the expression")
def self_endpoint_absent(b):
    _ref(b, "ref-2").update(target_path="#par:999999")

@fault("C05_references", "self range end not a labelled part of the expression")
def self_range_end_absent(b):
    _ref(b, "ref-2").update(target_path="#par:1", range_end="#par:999999")

@fault("C05_references", "self path correct number but wrong kind")
def self_path_kind(b):
    _ref(b, "ref-2").update(target_path="#sch:1", range_end=None)

@fault("C05_references", "range end correct number but wrong kind")
def self_range_kind(b):
    _ref(b, "ref-2").update(target_path="#par:1", range_end="#sch:2")

@fault("C05_references", "withdrawn without a target")
def withdrawn_unbound(b):
    _ref(b, "ref-1").update(resolution="withdrawn", explanation="withdrawal")

@fault("C01_acquisition", "white-space licence in a bundle marked releasable")
def blank_licence_releasable(b):
    b.rows("acquisition")[0]["licence"] = "   "; b.manifest["releasable"] = True

@fault("C01_acquisition", "white-space retrieval details only")
def blank_retrieval(b):
    b.rows("acquisition")[0].update(retrieved_from="  ", commit=None, release=None)

@fault("C01_replacement", "tombstone with an impossible publisher date")
def tombstone_bad_on(b):
    b.rows("source")[0]["withdrawn"] = dict(date_basis="publisher", on="2026-02-30", document="xx-test/1",
                                            reason="publisher_removed", observed_at="2026-03-01T00:00:00Z",
                                            text_retained=True)

@fault("C01_replacement", "tombstone with an integer text_retained")
def tombstone_int_retained(b):
    b.rows("source")[0]["withdrawn"] = dict(date_basis="first_seen_absent", document="xx-test/1",
                                            reason="publisher_removed", observed_at="2026-03-01T00:00:00Z",
                                            text_retained=1)

@fault("C05_references", "ambiguous with one candidate key listed twice (FLAG-40121)")
def ambiguous_duplicate_candidate(b):
    _ref(b, "ref-1").update(resolution="ambiguous", target_instrument=None, explanation=None,
                            candidates=["w:ee/a", "w:ee/a"])

@fault("K06_decision_citations", "parallel forms of one citation name different works (FLAG-40122)")
def parallel_different_works(b):
    _ref(b, "ref-d1")["target_instrument"] = "w:ee/external-a"
    _ref(b, "ref-d2")["target_instrument"] = "w:ee/external-b"

@fault("K06_decision_citations", "ECLI span ends before the printed identifier does (FLAG-40123)")
def ecli_cut_short(b):
    r = _ref(b, "ref-d1"); t, s, e = r["span"]; r["span"] = [t, s, e - 3]

# ---- running the suite ----
def apply(b, f):
    c = b.copy(); f(c); return c

_ALT = {}

def base_for(clean, fn, corpus=None):
    """The bundle a fault is planted in: the clean fixture, or for a fault that needs a document
    the base fixture lacks, the named extended fixture, which must itself pass every check."""
    name = getattr(fn, "base", None)
    if not name:
        return clean
    if name not in _ALT:
        from fixtures import synth
        from .checks import run_all
        alt = getattr(synth, "build_" + name)()
        bad = [r["check"] for r in run_all(alt, corpus)[0] if not r["ok"]]
        if bad:
            raise ValueError("fixture %s is not clean: %s" % (name, bad))
        _ALT[name] = alt
    return _ALT[name]

def run_suite(clean, corpus=None):
    """Returns (clean_ok, rows). rows: one dict per planted fault with rejected = its named check
    has ok False on the mutated bundle. A fault whose mutation raises counts as not rejected."""
    from .checks import run_all
    base, _ = run_all(clean, corpus)
    clean_ok = all(r["ok"] for r in base)
    rows = []
    for name, check, note, fn in FAULTS:
        try:
            res, _ = run_all(apply(base_for(clean, fn, corpus), fn), corpus)
            got = {r["check"]: r for r in res}
            rej = check in got and not got[check]["ok"]
            others = sorted(r["check"] for r in res if not r["ok"] and r["check"] != check)
            err = None
        except Exception as e:
            rej, others, err = False, [], repr(e)[:160]
        rows.append(dict(fault=name, check=check, note=note, rejected=rej, also=others, error=err))
    return clean_ok, rows

@fault("C05_references", "empty successor evidence (FLAG-40131)")
def successor_empty(b):
    r = _ref(b, "ref-1")
    t, s, _ = r["span"]
    r["successor_raw"] = [t, s, s]

@fault("C02_enums", "unrecognised successor kind (FLAG-40131)")
def successor_unknown(b):
    _ref(b, "ref-d1")["successor_kind"] = "unknown"

# ---- table 31 row key, table 2 own words, FLAG-40130, FLAG-40131, FLAG-20155 and 20157 ----
QUOTE_WORK = "w:ee/tsitaat-1"

def _raw(b, t):
    from .checks import Index
    return Index(b).text_bytes(t)

@fault("C01_acquisition", "no commit, no release and no retrieval time (table 31 row key)")
def retrieved_at_missing(b):
    b.rows("acquisition")[0].pop("retrieved_at")

@fault("C02_roles", "own words around children with the role marks dropped (table 2)")
def roles_hull(b):
    n = next(x for x in b.rows("node") if any(len(s) > 3 and s[3] for s in x.get("segments") or []))
    s = n["segments"]
    n["segments"] = [[s[0][0], min(x[1] for x in s), max(x[2] for x in s)]]

@fault("C05_references", "successor evidence in a text that is not held (FLAG-40131)")
def successor_unknown_text(b):
    _ref(b, "ref-1")["successor_raw"] = ["0" * 64, 0, 5]

@fault("C05_references", "successor evidence past the end of its text (FLAG-40131)")
def successor_past_end(b):
    r = _ref(b, "ref-1"); t = r["span"][0]; n = len(_raw(b, t))
    r["successor_raw"] = [t, n - 2, n + 5]

@fault("C05_references", "successor evidence that splits a multi-byte character (FLAG-40131)")
def successor_splits_char(b):
    r = _ref(b, "ref-1"); t = r["span"][0]; raw = _raw(b, t)
    i = next(i for i, c in enumerate(raw) if c >= 0x80)
    r["successor_raw"] = [t, i, i + 1]

@fault("C05_references", "citation inside a nested quotation owned by the host provision (FLAG-40130)", base="quoted")
def quote_ref_owned_by_host(b):
    _ref(b, "ref-q1")["from_key"] = nodes(b, "provision", work=QUOTE_WORK)[0]["node_key"]

@fault("C05_references", "citation inside a nested quotation owned by the outer quotation (FLAG-40130)", base="quoted")
def quote_ref_owned_by_outer(b):
    q = min(nodes(b, "quote", work=QUOTE_WORK), key=lambda n: n["segments"][0][1])
    _ref(b, "ref-q1")["from_key"] = q["node_key"]

@fault("K03_parties", "role_raw one byte short of the printed role word (FLAG-20155, FLAG-20157)")
def role_raw_cut_right(b):
    b.rows("party")[0]["role_raw"][2] -= 1

@fault("K03_parties", "role_raw starting inside the printed role word (FLAG-20155, FLAG-20157)")
def role_raw_cut_left(b):
    b.rows("party")[0]["role_raw"][1] += 1
