"""A clean synthetic bundle built with the reference key functions (key_spec = REF_SPEC).

It holds the cases the harness must accept: an act with lead-in and closing words, seven acts
with an identical provision (same content_key, different node_key), a same-day correction, one
text in two forms, a renumbered provision across two expressions, a decision with header,
parties, reasoning, operative part and a separate opinion, references (resolved, not held,
decision citations with a parallel), stated counts, the act index, a print-derived text and an
imported tax tree. All names and texts are invented."""
import hashlib
from glcv.bundle import Bundle
from glcv import keys
from glcv.checks import Index

RUN = "run-fixture-1"

def sha(b):
    return hashlib.sha256(b).hexdigest()

class N:
    """Node spec: kind, byte range (s, e) or a list of (s, e, role) own-word pieces, children."""
    def __init__(self, kind, span, children=(), **f):
        self.kind, self.span, self.children, self.f = kind, span, list(children), f

class Builder:
    def __init__(self, parser="fixture-parser-1"):
        self.parser = parser
        self._pk = 0
        self.b = Bundle(manifest={"key_spec": keys.REF_SPEC, "releasable": False,
                                  "fixture": "synth"}, tables={})
        self._trees = []

    def add(self, table, row):
        self.b.tables.setdefault(table, []).append(row)
        return row

    def source(self, data, path, media="text/plain", authority="official", **extra):
        h = sha(data)
        self.b.blobs[h] = data
        self.add("source", dict(source_sha256=h, bytes=len(data), **extra))
        aid = "acq:" + h[:16]
        self.add("acquisition", dict(acquisition_id=aid, source_sha256=h, media_type=media,
                                     holding="fixture", path=path, robots_state="allowed",
                                     licence="public-domain-official-text", authority=authority,
                                     retrieved_from="https://example.invalid/" + path,
                                     retrieved_at="2026-12-15T00:00:00Z"))
        return h, aid

    def text(self, src, aid, data, method="as_received", **extra):
        h = sha(data)
        self.b.blobs[h] = data
        self.add("text", dict(text_sha256=h, acquisition=aid, source_sha256=src,
                              extractor="fixture-1", offset_unit="utf8-bytes", method=method, **extra))
        return h

    def tree(self, work, expression, text_h, root, origin="built", import_ref=None, quality="ok"):
        rend = "r:" + sha((work + "|" + expression + "|" + text_h).encode())[:24]
        self.add("rendition", dict(rendition_id=rend, work=work, expression=expression, text=text_h))
        digests = {"text": text_h, "parser": self.parser}
        tid = keys.tree_id(work, expression, rend, digests)
        row = dict(tree_id=tid, rendition=rend, root_key=None, origin=origin, first_run=RUN,
                   build_spec={"expression": expression, "digests": digests})
        if import_ref:
            row["import_ref"] = import_ref
        self.add("tree", row)
        nodes = []
        def walk(spec, parent, path, ord_):
            nk = keys.node_key(tid, path)
            if isinstance(spec.span, tuple):
                seg = [[text_h, spec.span[0], spec.span[1], None]]
            else:
                seg = [[text_h, s, e, r] for s, e, r in spec.span]
            n = dict(tree_id=tid, node_key=nk, parent_key=parent, ord=ord_,
                     ord_source="label_ordering", kind=spec.kind, segments=seg,
                     basis="rule", state_printed="text", quality=quality)
            if spec.kind in ("provision", "paragraph", "point"):
                self._pk += 1   # opaque, minted in build order; stands in for the store's resolver
                n["provision_key"] = "p:fx-%04d" % self._pk
            n.update(spec.f)
            nodes.append(n)
            for i, c in enumerate(spec.children, 1):
                walk(c, nk, path + [i], i)
            return nk
        row["root_key"] = walk(root, None, [1], 1)
        self.b.tables.setdefault("node", []).extend(nodes)
        self._trees.append(tid)
        return tid, {n["node_key"]: n for n in nodes}

    def finish(self):
        """content_key from own words and subtree_key bottom-up, with the reference functions."""
        ix = Index(self.b)
        for n in ix.nodes:
            n["content_key"] = keys.content_key(ix.own_words(n))
        def sk(n):
            ch = ix.children.get(n["node_key"], [])
            parts = [(c["kind"], c["ord"], sk(c)) for c in ch]
            unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
            n["subtree_key"] = keys.subtree_key(n["content_key"], unread, parts)
            return n["subtree_key"]
        for t in self.b.rows("tree"):
            sk(ix.by_key[t["root_key"]])
        return self.b

def loc(data, sub, after=0):
    s = data.index(sub.encode("utf-8"), after)
    return (s, s + len(sub.encode("utf-8")))

ACT = ("Näidisseadus\nVastu võetud 01.02.2020\n"
       "§ 1. Reguleerimisala\n"
       "(1) Seadust kohaldatakse järgmistele isikutele:\n1) füüsilised isikud;\n2) juriidilised isikud,\n"
       "kui seadus ei sätesta teisiti.\n"
       "(2) Teine lõige kehtib koos tsiviilseadustiku §-ga 5.\n"
       "§ 2. Jõustumine\nSeadus jõustub 1. jaanuaril 2021 ja § 1 kohaldatakse kohe.\n")

def est_act(B):
    d = ACT.encode()
    src, aid = B.source(d, "ee/seadus-1/2020.txt")
    t = B.text(src, aid, d)
    L = lambda s, a=0: loc(d, s, a)
    p1s = L("(1) Seadust")[0]
    p1e = L("teisiti.")[1]
    para1 = N("paragraph", [(p1s, L("isikutele:")[1], "lead_in"), (L("kui seadus")[0], p1e, "closing")],
              [N("point", (L("1) füüs")[0], L("isikud;")[1]), label_raw="1)", label_source="text"),
               N("point", (L("2) jur")[0], L("isikud,")[1]), label_raw="2)", label_source="text")],
              label_raw="(1)", label_source="text")
    para2 = N("paragraph", (L("(2) Teine")[0], L("§-ga 5.")[1]), label_raw="(2)", label_source="text")
    prov1 = N("provision", (L("§ 1.")[0], L("§-ga 5.")[1]),
              [N("heading", L("Reguleerimisala")), para1, para2], label_raw="§ 1.", label_source="text")
    s2 = L("§ 2.")[0]
    prov2 = N("provision", (s2, len(d) - 1),
              [N("heading", L("Jõustumine")), N("paragraph", (L("Seadus jõustub")[0], len(d) - 1))],
              label_raw="§ 2.", label_source="text")
    root = N("instrument", (0, len(d)),
             [N("heading", L("Näidisseadus")), N("enacting_words", L("Vastu võetud 01.02.2020")), prov1, prov2])
    tid, nodes = B.tree("w:ee/seadus-1", "2020-02-01", t, root)
    byk = {(n["kind"], n.get("label_raw")): n for n in nodes.values()}
    pk2 = byk[("paragraph", "(2)")]["node_key"]
    s, e = L("tsiviilseadustiku §-ga 5")
    B.add("reference", dict(ref_id="ref-1", from_key=pk2, span=[t, s, e], role="citation",
                            temporal_mode="ambulatory", resolution="not_held",
                            explanation="cited act not in the held corpus"))
    j = [n for n in nodes.values() if n["kind"] == "paragraph" and n.get("label_raw") is None][0]
    s, e = L("§ 1 kohaldatakse")
    B.add("reference", dict(ref_id="ref-2", from_key=j["node_key"], span=[t, s, s + len("§ 1".encode())],
                            role="citation", temporal_mode="static", static_date="2020-02-01",
                            resolution="self", target_instrument="w:ee/seadus-1"))
    for kind, c in (("provision", 2), ("paragraph", 3), ("point", 2)):
        B.add("stated_count", dict(tree_id=tid, kind=kind, count=c, basis="contents_list"))
    B.add("index_act", dict(act="ee/seadus-1", instrument_id="w:ee/seadus-1", provisions=2))
    return tid

def seven(B):
    for i in range(1, 8):
        title = "Määrus nr %d" % i
        d = (title + "\n§ 1. Määrus jõustub üldises korras.\n").encode()
        src, aid = B.source(d, "ee/maarus-%d/2021.txt" % i)
        t = B.text(src, aid, d)
        root = N("instrument", (0, len(d)), [N("heading", loc(d, title)),
                 N("provision", loc(d, "§ 1. Määrus jõustub üldises korras."), label_raw="§ 1.", label_source="text")])
        B.tree("w:ee/maarus-%d" % i, "2021-01-01", t, root)
        B.add("index_act", dict(act="ee/maarus-%d" % i, instrument_id="w:ee/maarus-%d" % i, provisions=1))

def correction(B):
    d1 = "Korraldus 9\n§ 1. Tähtaeg on 1. märts.\n".encode()
    d2 = "Korraldus 9\n§ 1. Tähtaeg on 1. aprill.\n".encode()
    s1, _ = B.source(d1, "ee/korraldus-9/a.txt")
    s2, aid = B.source(d2, "ee/korraldus-9/b.txt", replaces=s1, replacement_kind="correction")
    t = B.text(s2, aid, d2)
    root = N("instrument", (0, len(d2)), [N("heading", loc(d2, "Korraldus 9")),
             N("provision", loc(d2, "§ 1. Tähtaeg on 1. aprill."), label_raw="§ 1.", label_source="text")])
    B.tree("w:ee/korraldus-9", "2022-03-01", t, root)
    B.add("index_act", dict(act="ee/korraldus-9", instrument_id="w:ee/korraldus-9", provisions=1))

def two_forms(B):
    html = "<p>Teadaanne</p>\n<p>§ 1. Kord kehtib.</p>\n".encode()
    plain = "Teadaanne\n§ 1. Kord kehtib.\n".encode()
    src, aid = B.source(html, "ee/teadaanne/page.html", media="text/html")
    t = B.text(src, aid, plain, method="markup_stripped")
    B.text(src, aid, html, method="as_received", form_of=t)   # the received form beside the stripped one
    root = N("instrument", (0, len(plain)), [N("heading", loc(plain, "Teadaanne")),
             N("provision", loc(plain, "§ 1. Kord kehtib."), label_raw="§ 1.", label_source="text")])
    B.tree("w:ee/teadaanne", "2023-01-01", t, root)

def renumbered(B):
    for exp, lab in (("2020-01-01", "§ 3."), ("2022-01-01", "§ 4.")):
        d = ("Muudetav seadus\n%s Andmed säilitatakse viis aastat.\n" % lab).encode()
        src, aid = B.source(d, "ee/muudetav/%s.txt" % exp)
        t = B.text(src, aid, d)
        root = N("instrument", (0, len(d)), [N("heading", loc(d, "Muudetav seadus")),
                 N("provision", loc(d, lab + " Andmed säilitatakse viis aastat."), label_raw=lab, label_source="text")])
        B.tree("w:ee/muudetav", exp, t, root)
    B.add("index_act", dict(act="ee/muudetav", instrument_id="w:ee/muudetav", provisions=1))

DEC = ("ECLI:EE:RK:2024:3.2.1.5.24\nRiigikohus\nKohtuotsus 12.03.2024\n"
       "Hageja: AS Näidis\nKostja: OÜ Proov\n"
       "PÕHJENDUSED\n1. Kohus arvestab otsust ECLI:EE:RK:2019:3.2.1.1.19 (RKKKo 3-2-1-1-19).\n"
       "2. Hagi on põhjendatud.\n"
       "RESOLUTSIOON\nHagi rahuldada.\n"
       "ERIARVAMUS\nKohtunik on eriarvamusel.\n")

def decision(B):
    d = DEC.encode()
    src, aid = B.source(d, "ee/rk/3-2-1-5-24.txt")
    t = B.text(src, aid, d)
    L = lambda s: loc(d, s)
    end = lambda a, b: (L(a)[0], L(b)[1])
    root = N("decision", (0, len(d)), [
        N("header", end("ECLI:EE:RK:2024", "OÜ Proov"), [
            N("heading", L("ECLI:EE:RK:2024:3.2.1.5.24")), N("heading", L("Riigikohus")),
            N("note", L("Kohtuotsus 12.03.2024")),
            N("party", L("Hageja: AS Näidis")), N("party", L("Kostja: OÜ Proov"))]),
        N("reasoning", end("PÕHJENDUSED", "on põhjendatud."), [
            N("heading", L("PÕHJENDUSED")),
            N("paragraph", end("1. Kohus", "3-2-1-1-19)."), label_raw="1.", label_source="text"),
            N("paragraph", L("2. Hagi on põhjendatud."), label_raw="2.", label_source="text")]),
        N("operative_part", end("RESOLUTSIOON", "Hagi rahuldada."), [
            N("heading", L("RESOLUTSIOON")), N("paragraph", L("Hagi rahuldada."))]),
        N("opinion", end("ERIARVAMUS", "eriarvamusel."), [
            N("heading", L("ERIARVAMUS")), N("paragraph", L("Kohtunik on eriarvamusel."))])])
    tid, nodes = B.tree("w:ee-rk/3-2-1-5-24", "2024-03-12", t, root)
    for n in nodes.values():
        n["ord_source"] = "file_order"
    by = lambda k: [n for n in nodes.values() if n["kind"] == k]
    B.add("decision", dict(decision_id="ee-rk/3-2-1-5-24", court_id="ee-rk", decision_type="judgment",
                           held_form="full_text", tree_id=tid,
                           official_ids=[["ecli", "ECLI:EE:RK:2024:3.2.1.5.24"]], decision_date="2024-03-12"))
    for pn, name, role, raw in zip(sorted(by("party"), key=lambda n: n["ord"]), ("AS Näidis", "OÜ Proov"),
                                   ("claimant", "defendant"), ("Hageja", "Kostja")):
        s, e = L(name)
        rs, re_ = L(raw)
        B.add("party", dict(node=pn["node_key"], name_span=[t, s, e], name_raw=name, role=role,
                            role_raw=[t, rs, re_]))
    B.add("opinion", dict(node=by("opinion")[0]["node_key"], opinion_type="dissent"))
    s, e = L("3.2.1.5.24")
    B.add("docket", dict(decision="ee-rk/3-2-1-5-24", role="lead", number_norm="3-2-1-5-24",
                         number_raw=[t, s, e]))
    p1 = [n for n in by("paragraph") if n.get("label_raw") == "1."][0]["node_key"]
    s, e = L("ECLI:EE:RK:2019:3.2.1.1.19")
    B.add("reference", dict(ref_id="ref-d1", from_key=p1, span=[t, s, e], role="citation",
                            temporal_mode="unstated", resolution="not_held", cited_as="ecli",
                            explanation="cited decision not in the held corpus"))
    s, e = L("RKKKo 3-2-1-1-19")
    B.add("reference", dict(ref_id="ref-d2", from_key=p1, span=[t, s, e], role="citation",
                            temporal_mode="unstated", resolution="not_held", cited_as="docket",
                            parallel_of="ref-d1", explanation="cited decision not in the held corpus"))
    return tid

def printed(B):
    pdf = b"%PDF-1.4\n% fixture bytes standing for a scanned gazette page\n%%EOF\n"
    d = "Leht 1\nMäärus 77\n§ 1. Kord kehtib kogu riigis.\n".encode()
    src, aid = B.source(pdf, "ee/maarus-77/gazette.pdf", media="application/pdf")
    t = B.text(src, aid, d, method="text_layer", page_map=[[1, 0, len(d)]])
    root = N("instrument", (0, len(d)), [N("furniture", loc(d, "Leht 1")), N("heading", loc(d, "Määrus 77")),
             N("provision", loc(d, "§ 1. Kord kehtib kogu riigis."), label_raw="§ 1.", label_source="text")])
    B.tree("w:ee/maarus-77", "1999-05-05", t, root, quality="print_derived")
    B.add("index_act", dict(act="ee/maarus-77", instrument_id="w:ee/maarus-77", provisions=1))

def imported(B):
    d = "Maksuseaduse näide\n§ 1. Maksumäär on 22 protsenti.\n".encode()
    src, aid = B.source(d, "ee/maksuseadus/2025.txt")
    t = B.text(src, aid, d)
    root = N("instrument", (0, len(d)), [N("heading", loc(d, "Maksuseaduse näide")),
             N("provision", loc(d, "§ 1. Maksumäär on 22 protsenti."), label_raw="§ 1.", label_source="text")])
    B.tree("w:ee/maksuseadus", "2025-01-01", t, root, origin="imported",
           import_ref="tax-profile:ee/maksuseadus@fixture")

def quoted(B):
    """A citation printed inside a nested quotation and again after it (table 11: different owners)."""
    label = "§ 12 lõige 3".encode()
    data = b"X " + "« „".encode() + label + "“ » ".encode() + label
    start = data.index(label); end = start + len(label)
    src, aid = B.source(data, "ee/tsitaat-1/2024.txt")
    t = B.text(src, aid, data)
    inner = N("quote", (start - 3, end + 3), [N("paragraph", (start - 3, end + 3))])
    outer = N("quote", (2, len(data) - len(label) - 1),
              [N("note", (2, start - 3)), inner, N("note", (end + 3, end + 6))])
    whole = (0, len(data))
    tid, nodes = B.tree("w:ee/tsitaat-1", "2024-01-01", t, N("instrument", whole, [N("provision", whole, [
        N("heading", (0, 2)), outer, N("paragraph", (end + 7, len(data)))])]))
    for n in nodes.values():
        n["ord_source"] = "file_order"
    own = next(k for k, n in nodes.items() if n["kind"] == "paragraph" and n["segments"][0][1] < start)
    B.add("reference", dict(ref_id="ref-q1", from_key=own, span=[t, start, end], role="citation",
                            temporal_mode="unstated", resolution="not_held",
                            explanation="cited act not in the held corpus"))

def build(parser="fixture-parser-1", extra=()):
    B = Builder(parser)
    for f in (est_act, seven, correction, two_forms, renumbered, decision, printed, imported) + tuple(extra):
        f(B)
    b = B.finish()
    b.manifest["inventory"] = [s["source_sha256"] for s in b.rows("source")]
    return b

def build_quoted(parser="fixture-parser-1"):
    """The fixture plus the nested quotation document (kept apart: regressions count the base rows)."""
    return build(parser, extra=(quoted,))

if __name__ == "__main__":
    import sys
    build().save(sys.argv[1])
