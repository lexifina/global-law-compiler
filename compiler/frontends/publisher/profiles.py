"""Per-format lookup tables of the publisher family: element local name -> what the adapter does with it.
Actions as in the UK table: NODE makes a node of a kind; TRANSPARENT makes none and passes its children up;
INLINE makes none (its words belong to the nearest node); LABEL is the designation of the enclosing node.
An element not listed becomes an `unparsed` node with a reason. Elements inside a QUOTE element are quoted
text: a unit there that would be a provision of this instrument becomes a division of the quote, so quoted
amending text never counts as a provision of the instrument and carries no provision key."""

INLINE_HTML = {"span", "i", "b", "u", "em", "strong", "sup", "sub", "br", "a", "small", "big", "font", "s", "strike"}
TABLE_PASS = {"thead", "tbody", "tfoot", "colgroup", "col", "caption", "tgroup", "colspec", "spanspec"}


class Profile:
    """One publisher format. Fields are plain sets and dicts; `kind_rule(els, e)` may override the table
    for an element by its context (returns an action tuple or None)."""

    def __init__(self, name, cc, **kw):
        self.name, self.cc = name, cc
        self.NODE = kw.get("NODE", {})
        self.TRANSPARENT = set(kw.get("TRANSPARENT", ()))
        self.INLINE = set(kw.get("INLINE", ())) | INLINE_HTML
        self.LABEL = set(kw.get("LABEL", ()))
        self.HEADING = set(kw.get("HEADING", ()))       # loose words owned by these become heading children
        self.BLOCK = set(kw.get("BLOCK", ()))           # a line break goes before these
        self.EDITORIAL = set(kw.get("EDITORIAL", ()))   # publisher-added words, never enacted text
        self.QUOTE = set(kw.get("QUOTE", ()))
        self.REF = dict(kw.get("REF", {}))              # element -> attribute holding the address
        self.kind_rule = kw.get("kind_rule")          # (els, e, cx) -> action tuple or None; cx.txt(i) may be None
        self.restructure = kw.get("restructure")      # (root Spec, els, cx) -> None: regroup flat units
        self.FURN_IN_QUOTE = set(kw.get("FURN_IN_QUOTE", ()))
        self.licence = kw["licence"]
        self.ref_grammar = kw["ref_grammar"]
        self.ref_target = kw.get("ref_target")        # (id map, e, address) -> address to resolve, or None: no citation
        # element -> attribute naming the id of a note it calls (a note call, never a citation; table 23 anchor)
        self.ANCHOR = dict(kw.get("ANCHOR", {}))
        self.NS = set(kw.get("NS", ()))                 # native namespace URIs (FLAG-30118); empty: no check
        # attribute holding the publisher's absolute identifier (FLAG-30119); kept as a multimap, never a key
        self.IDENT = kw.get("IDENT")


# ---- California CAML (bills as chaptered; leginfo bulk) -------------------------------------------------
CAML = Profile(
    "caml", "us-ca",
    NODE={"MeasureDoc": "instrument", "Description": "furniture", "Preamble": "enacting_words",
          "BillSection": "provision", "ActionLine": "paragraph", "Fragment": "quote", "Act": "quote",
          "LawSection": "division", "LawHeading": "division", "LawHeadingText": "heading",
          "BudgetItem": "paragraph", "BudgetHeading": "heading", "h1": "heading", "h2": "heading",
          "h3": "heading", "TipIn": "editorial", "table": "table", "tr": "row", "td": "cell", "th": "cell",
          "img": "figure"},
    TRANSPARENT={"Bill", "Content", "LawSectionVersion", "LawHeadingVersion", "BudgetHeadingText",
                 "div", "ul", "ol", "li", "blockquote"} | TABLE_PASS,
    INLINE={"DocName", "Positioning", "Fraction", "Numerator", "Denominator", "NumSpan", "LabelledField", "p"},
    LABEL={"Num"},
    HEADING={"Num", "LawHeadingText", "BudgetHeading", "h1", "h2", "h3"},
    BLOCK={"p", "li", "div"},
    EDITORIAL={"TipIn"},
    QUOTE={"Fragment", "Act"},
    REF={"ActionLine": "href"},
    licence="Cal. Gov. Code \u00a7\u00a7 10248, 10248.5; source notices preserved",
    ref_grammar="us-ca-caml-ref/1",
)

def _inside(els, e, names):
    p = e.parent
    while p is not None and p >= 0:
        if els[p].name in names:
            return True
        p = els[p].parent
    return False


def caml_rule(els, e, cx):
    """CAML: a BillSection inside quoted text (Fragment) is a section of the quoted measure, not of this one."""
    if e.name == "BillSection" and _inside(els, e, ("Fragment", "Act")):
        return ("node", "division")
    return None


CAML.kind_rule = caml_rule


# ---- USLM (Office of the Law Revision Counsel; court rules appendices) ----------------------------------
USLM = Profile(
    "uslm", "us",
    NODE={"courtRules": "instrument", "uscDoc": "instrument", "meta": "furniture", "toc": "furniture",
          "layout": "furniture", "header": "furniture", "tocItem": "furniture",
          "title": "division", "subtitle": "division", "chapter": "division", "subchapter": "division",
          "part": "division", "subpart": "division", "division": "division", "article": "division",
          "level": "division", "courtRule": "provision", "section": "provision",
          "subsection": "paragraph", "paragraph": "subparagraph", "subparagraph": "point", "clause": "indent",
          "subclause": "indent", "item": "indent", "subitem": "indent", "subsubitem": "indent",
          "heading": "heading", "subheading": "heading", "notes": "editorial", "note": "editorial",
          "sourceCredit": "editorial", "quotedContent": "quote", "table": "table", "tr": "row", "td": "cell",
          "th": "cell", "img": "figure", "signature": "signature", "signatures": "signature"},
    TRANSPARENT={"main", "content_wrapper"} | TABLE_PASS,
    INLINE={"chapeau", "content", "continuation", "p", "inline", "date", "ref", "name", "term", "def",
            "shortTitle", "quotedText", "entity", "marker", "role", "proviso"},
    LABEL={"num"},
    HEADING={"num", "heading", "subheading"},
    BLOCK={"chapeau", "content", "continuation", "p"},
    EDITORIAL={"notes", "note", "sourceCredit"},
    QUOTE={"quotedContent"},
    REF={"ref": "href"},
    ANCHOR={"ref": "idref"},
    licence="U.S. federal work (17 U.S.C. \u00a7 105)",
    ref_grammar="us-uslm-ref/1",
)

USLM_NUMBERED = {"courtRule", "section", "subsection", "paragraph", "subparagraph", "clause", "subclause", "item",
                 "subitem", "subsubitem", "level"}


def uslm_rule(els, e, cx):
    """USLM: a rule or section inside quoted text is a division of the quote; `level` inside a numbered unit
    is an indent of that unit (at the top it groups units, a division)."""
    n = e.name
    if n in ("courtRule", "section") and _inside(els, e, ("quotedContent",)):
        return ("node", "division")
    if n == "level" and e.parent >= 0 and els[e.parent].name in USLM_NUMBERED:
        return ("node", "indent")
    return None


USLM.kind_rule = uslm_rule

# ---- gesetze-im-internet.de (GII, Germany; one <norm> per unit, flat, outline in gliederungskennzahl) ---
GII_FORMULA = ("eingangsformel", "schlussformel")
GII = Profile(
    "gii", "de",
    NODE={"dokumente": "instrument", "jurabk": "furniture", "amtabk": "furniture", "kurzue": "furniture",
          "langue": "furniture", "ausfertigung-datum": "furniture", "fundstelle": "furniture",
          "standangabe": "furniture", "gliederungskennzahl": "furniture", "titel": "heading",
          "gliederungstitel": "heading", "fussnoten": "editorial", "Footnotes": "editorial",
          "FnArea": "editorial", "table": "table", "tr": "row", "row": "row", "td": "cell", "th": "cell",
          "entry": "cell", "img": "figure"},
    TRANSPARENT={"metadaten", "gliederungseinheit", "textdaten", "text", "Content", "DL", "tbody", "thead"}
    | TABLE_PASS,
    INLINE={"P", "DT", "DD", "LA", "BR", "pre", "NB", "B", "I", "U", "SP", "SUP", "SUB", "FnR", "noindex",
            "Title", "Subtitle", "small", "F", "kommentar"},
    LABEL={"enbez", "gliederungsbez"},
    HEADING={"enbez", "gliederungsbez", "titel", "gliederungstitel"},
    BLOCK={"P", "DT", "pre", "Title"},
    EDITORIAL={"fussnoten", "Footnotes", "FnArea"},
    QUOTE=set(),
    REF={},
    licence="Free use and reuse of German norms; official GovData terms",
    ref_grammar="de-gii-ref/1",
)


def gii_rule(els, e, cx):
    """GII: a norm with an enbez is a provision (the publisher counts every enbez norm);
    a norm with a gliederungseinheit is a division; the head norm (metadata, notes) makes no node."""
    if e.name != "norm":
        return None
    for c in e.children:
        if els[c].name == "metadaten":
            for g in els[c].children:
                if els[g].name == "enbez":
                    # every enbez norm is a publisher unit (the stated count includes the
                    # Eingangsformel), so all are provisions.
                    return ("node", "provision")
                if els[g].name == "gliederungseinheit":
                    return ("node", "division")
    return ("pass", None)


def gii_depth(els, sp, cx):
    """Outline depth of a GII division from its gliederungskennzahl (three digits a level)."""
    e = els[sp.el]
    for c in e.children:
        if els[c].name == "metadaten":
            for g in els[c].children:
                if els[g].name == "gliederungseinheit":
                    for k in els[g].children:
                        if els[k].name == "gliederungskennzahl":
                            t = (cx.own_text(k) or "").strip()
                            if t.isdigit() and len(t) % 3 == 0:
                                return len(t) // 3
    return None


def gii_restructure(root, els, cx):
    """Nest the flat norms: a division takes the units after it until a division at its depth or above."""
    flat, root.children, stack = root.children, [], []
    for sp in flat:
        d = gii_depth(els, sp, cx) if sp.kind == "division" and sp.el is not None else None
        if d is not None:
            while stack and stack[-1][0] >= d:
                stack.pop()
            (stack[-1][1].children if stack else root.children).append(sp)
            stack.append((d, sp))
        else:
            (stack[-1][1].children if stack else root.children).append(sp)
    def hull(sp):
        for c in sp.children:
            hull(c)
            sp.e = max(sp.e, c.e)
            sp.s = min(sp.s, c.s)
    hull(root)


GII.kind_rule, GII.restructure = gii_rule, gii_restructure

# ---- Akoma Ntoso, Italian Senate (dati.senato.it dump: bills, amendments, sitting reports) --------------
AKN_DOC = {"act", "bill", "amendment", "debate", "doc", "documentCollection"}
AKN = Profile(
    "akn", "it",
    NODE={"akomaNtoso": "instrument", "meta": "furniture", "coverPage": "furniture", "preface": "furniture",
          "preamble": "enacting_words", "conclusions": "signature", "article": "provision",
          "paragraph": "paragraph", "point": "point", "chapter": "division", "section": "division",
          "part": "division", "title": "division", "hcontainer": "division", "debateSection": "division",
          "tblock": "division", "heading": "heading", "subheading": "heading", "speech": "paragraph",
          "narrative": "paragraph", "block": "paragraph", "question": "paragraph", "answer": "paragraph",
          "amendmentContent": "quote", "quotedStructure": "quote", "table": "table", "tr": "row", "td": "cell",
          "th": "cell", "img": "figure", "authorialNote": "note"},
    TRANSPARENT={"body", "mainBody", "debateBody", "amendmentBody", "collectionBody", "content", "intro",
                 "wrapUp", "list", "ul", "ol", "li", "div", "interstitial", "container", "attachments",
                 "components", "component", "blockList", "item", "listIntroduction", "listWrapUp",
                 "blockContainer"} | TABLE_PASS,
    INLINE={"p", "A", "eol", "eop", "docProponent", "docNumber", "docType", "docTitle", "docStatus",
            "docIntroducer", "docDate", "docPurpose", "from", "recordedTime", "ref", "mref", "rref",
            "affectedDocument", "documentRef", "inline", "date", "person", "role", "organization", "term",
            "quotedText", "def", "entity", "location", "session", "legislature", "shortTitle", "u", "del",
            "ins", "noteRef", "marker", "outcome"},
    LABEL={"num"},
    HEADING={"num", "heading", "subheading"},
    BLOCK={"p", "li", "div", "block", "tblock", "interstitial"},
    EDITORIAL=set(),
    QUOTE={"amendmentContent", "quotedStructure"},
    REF={"ref": "href", "affectedDocument": "href", "documentRef": "href"},
    licence="not_recorded",
    ref_grammar="it-akn-senato-ref/1",
)


def akn_rule(els, e, cx):
    """AKN: the document element under akomaNtoso is the instrument itself (no node); a bill or doc under
    attachments is an annex of it; an article inside amending text is a division of the quote."""
    n = e.name
    if n in AKN_DOC:
        par = els[e.parent].name if e.parent is not None and e.parent >= 0 else None
        if par == "akomaNtoso":
            return ("pass", None)
        if par in ("attachments", "component", "components", "documentRef") or _inside(els, e, ("attachments",)):
            return ("node", "annex")
        return ("pass", None)
    if n == "article" and _inside(els, e, ("amendmentContent", "quotedStructure")):
        return ("node", "division")
    if n == "art" and _akn_art_designation(els, e):
        return ("node", "heading")
    return None


def _akn_art_designation(els, e):
    """Senate amendment texts close with <p><art><numart>Art. 2</numart></art></p>: the designation of the
    article the amendment is filed to. Only that shape, inside amendmentContent, is a heading; any other
    art (other parent, other children, outside amendment text) stays unparsed."""
    if e.parent is None or e.parent < 0 or els[e.parent].name != "p":
        return False
    if not _inside(els, e, ("amendmentContent",)):
        return False
    return len(e.children) > 0 and all(els[c].name == "numart" for c in e.children)


AKN_NOT_CITED = {"TLCPerson", "TLCRole", "TLCOrganization", "TLCLocation", "TLCEvent", "TLCTerm", "TLCObject"}


def akn_ref_target(idmap, e, u):
    """AKN: "#id" names an entry of the file's metadata; a speaker, role or body is no citation (kept as
    published, never linked); an activeRef or TLC concept gives its href; an id of the text itself is self."""
    if not u.startswith("#"):
        return u
    hit = idmap.get(u[1:])
    if hit is None:
        return u
    name, href = hit
    if name in AKN_NOT_CITED:
        return None
    return href or u


AKN.kind_rule, AKN.ref_target = akn_rule, akn_ref_target
# FLAG-30118: the native vocabularies (namespace URIs) of each format; "" is no namespace. An element in any
# other namespace (also a scoped default or a reset inside a namespaced document) has no native role.
XHTML = "http://www.w3.org/1999/xhtml"
CAML.NS = {"http://lc.ca.gov/legalservices/schemas/caml.1#", XHTML}
USLM.NS = {"http://xml.house.gov/schemas/uslm/1.0", XHTML}
USLM.IDENT = "identifier"
GII.NS = {""}
AKN.NS = {"http://www.akomantoso.org/2.0", "http://docs.oasis-open.org/legaldocml/ns/akn/3.0", "http://docs.oasis-open.org/legaldocml/ns/akn/3.0/CSD02",
          "http://docs.oasis-open.org/legaldocml/ns/akn/3.0/CSD03"}

PROFILES = {"caml": CAML, "uslm": USLM, "gii": GII, "akn": AKN}
