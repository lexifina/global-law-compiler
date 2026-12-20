"""Dates from the publisher's metadata block and territorial extent from the enacted words of one CLML file.

Dates: ukm:Made and ukm:EnactmentDate give an event of kind "enacted"; ukm:Laid and ukm:Sifted an event of kind
"other" (native name kept); each ukm:DateTime inside ukm:ComingIntoForce gives a version row "in_force" from that
day for the instrument. When the block lists several days, which parts each day covers is not stated, so every row
carries ext.parts_unstated. Dates inside ukm:UnappliedEffects date amendments made by other instruments (effect
data), so they give no row here. The held files are the editions as enacted or made; nothing later is asserted.

Extent: a sentence of the instrument's body (not in a quoted amendment, a note or editorial matter) that says
"This Act|These Regulations|... extend(s) to <places>." where every place is England, Wales, Scotland, Northern
Ireland, Great Britain or the United Kingdom. Anything else (exceptions, "apply in relation to", other places,
statements about single provisions, two statements that disagree) gives no row and is counted.
"""
import datetime, re
from .scan import LEG_NS, META_NS

DATE = re.compile(r"\d{4}-\d{2}-\d{2}\Z")
EVENTS = {"Made": "enacted", "EnactmentDate": "enacted", "Laid": "other", "Sifted": "other"}
SKIP_UNDER = {"UnappliedEffects", "UnappliedEffect"}
OUTSIDE = {"BlockAmendment", "BlockExtract", "ExplanatoryNotes", "EarlierOrders", "Footnote", "Footnotes",
           "Commentary", "Commentaries", "MarginNote", "MarginNotes"}
BODIES = {"Body"}
SUBJECT = rb"(?:These|This|these|this) (?:Regulations|Order|Act|Rules|Scheme|instrument|Measure|Byelaws|Directions)"
HEAD = re.compile(SUBJECT + rb" (?:shall )?extends? to ")
STMT = re.compile(SUBJECT + rb" (?:shall )?extends? to ((?:the )?[A-Za-z ,]+?)(?: only)?\.")
PLACE = {"England": ("gb-eng",), "Wales": ("gb-wls",), "Scotland": ("gb-sct",), "Northern Ireland": ("gb-nir",),
         "Great Britain": ("gb-eng", "gb-wls", "gb-sct"),
         "the United Kingdom": ("gb-eng", "gb-wls", "gb-sct", "gb-nir"),
         "United Kingdom": ("gb-eng", "gb-wls", "gb-sct", "gb-nir")}
EW = "\x00EW\x00"


def day(v):
    if not v or not DATE.match(v):
        return None
    try:
        datetime.date.fromisoformat(v)
    except ValueError:
        return None
    return v


def _anc(els, e, ns=None):
    """Names of the ancestors; with ns, only ancestors bound to one of those namespaces."""
    while e.parent is not None and e.parent >= 0:
        e = els[e.parent]
        if ns is None or e.ns in ns:
            yield e.name


def dates(els, src_sha, subject, observed_on):
    """-> (event rows, version rows, stats)."""
    ev, ve, st = [], [], {"dates_bad": 0}
    for e in els:
        if (e.name not in EVENTS and e.name != "ComingIntoForce") or e.ns not in META_NS:
            continue
        an = set(_anc(els, e))
        if "Metadata" not in set(_anc(els, e, META_NS)) or an & SKIP_UNDER:
            continue
        if e.name in EVENTS:
            d = day(e.attrs.get("Date"))
            if d is None:
                st["dates_bad"] += 1
                continue
            x = {"native": e.name}
            if e.attrs.get("Class"):
                x["class"] = e.attrs["Class"]
            if e.attrs.get("Time"):
                x["time"] = e.attrs["Time"]
            ev.append(dict(subject=subject, kind=EVENTS[e.name], date=d, precision="day",
                           evidence={"field": e.qname, "span": [src_sha, e.start, e.end]},
                           basis="publisher_metadata", ext=x))
            continue
        ds = [els[c] for c in e.children if els[c].name == "DateTime" and els[c].ns in META_NS]
        rows = []
        for c in ds:
            d = day(c.attrs.get("Date"))
            if d is None:
                st["dates_bad"] += 1
                continue
            rows.append(dict(subject=subject, assertion="in_force", valid_from=d, observed_on=observed_on,
                             date_basis="publisher_metadata", basis="publisher_markup",
                             evidence={"field": e.qname + "/" + c.qname, "span": [src_sha, c.start, c.end]},
                             ext={"native": "ComingIntoForce"}))
        if len(rows) > 1:
            for r in rows:
                r["ext"]["parts_unstated"] = True
        ve.extend(rows)
    return ev, ve, st


LOOSE = re.compile(rb"(?i)\b(?:these|this) (?:regulations|order|act|rules|scheme|instrument|measure|byelaws|directions)"
                   rb"\b[^.]{0,200}?\bextends? to\b")


def places(words):
    """'England and Wales, Scotland and Northern Ireland' -> sorted territory codes, or None if any part is unknown."""
    w = words.strip().replace("England and Wales", EW)
    out = set()
    for part in re.split(r", and |, | and ", w):
        part = part.strip()
        if part == EW:
            out.update(("gb-eng", "gb-wls"))
        elif part in PLACE:
            out.update(PLACE[part])
        else:
            return None
    return tuple(sorted(out)) if out else None


def extent(els, ext, A, text_sha, subject):
    """-> (extent rows, stats). Only whole-instrument statements at the start of a sentence in the body."""
    found, st = [], {"extent_statements": 0, "extent_unparsed": 0}
    for e in els:
        if e.name != "Text" or ext[e.i] is None or e.ns not in LEG_NS:
            continue
        an = set(_anc(els, e))
        if not set(_anc(els, e, LEG_NS)) & BODIES or an & OUTSIDE:
            continue
        s, t = ext[e.i]
        w = A[s:t]
        if b"xtend" not in w:
            continue
        hits = []
        for m in STMT.finditer(w):
            if w[m.start():m.start() + 1] == b"T" and (m.start() == 0 or w[max(0, m.start() - 2):m.start()] == b". "):
                hits.append(m)
        loose = len(LOOSE.findall(w))
        good = []
        for m in hits:
            p = places(m.group(1).decode("utf-8", "replace"))
            if p is not None:
                good.append((m, p))
        st["extent_unparsed"] += max(0, loose - len(good))
        for m, p in good:
            found.append((p, [text_sha, s + m.start(), s + m.end()]))
    st["extent_statements"] = len(found)
    if not found or len({p for p, _ in found}) != 1:
        if len({p for p, _ in found}) > 1:
            st["extent_unparsed"] += len(found)
        return [], st
    p, span = found[0]
    return [dict(subject=subject, territory=c, basis="stated", evidence={"span": span, "words": "enacted"})
            for c in p], st
