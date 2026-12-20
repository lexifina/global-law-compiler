"""Byte-span scanner for publisher XML. Elements keep their byte offsets in the unchanged (unpacked) file, so
nesting and exact rebuild are checked on the bytes. Strict: a close tag that does not match is an error."""
import re

TOK = re.compile(rb"<!--.*?-->|<!\[CDATA\[(.*?)\]\]>|<\?.*?\?>|<![^>]*>|</([^\s>]+)\s*>"
                 rb"|<([^\s/>!?]+)((?:[^>\"']|\"[^\"]*\"|'[^']*')*?)(/?)>", re.S)
ATTR = re.compile(rb"([\w:.-]+)\s*=\s*(?:\"([^\"]*)\"|'([^']*)')")


BOM = b"\xef\xbb\xbf"


XML_MAP = {"xml": "http://www.w3.org/XML/1998/namespace"}
LEG = "http://www.legislation.gov.uk/namespaces/legislation"
META = "http://www.legislation.gov.uk/namespaces/metadata"
XHTML = "http://www.w3.org/1999/xhtml"
MATHML = "http://www.w3.org/1998/Math/MathML"
DC = "http://purl.org/dc/elements/1.1/"
# an element with no bound namespace (fixtures and unbound prefixes) is read as the publisher's own vocabulary
LEG_NS = (LEG, None)
META_NS = (META, None)
OWN_NS = (LEG, META, None)
READ_NS = frozenset((LEG, META, XHTML, MATHML, None))


class ScanError(ValueError):
    pass


class El:
    __slots__ = ("i", "name", "qname", "start", "end", "parent", "raw", "children", "_a", "ns")

    def __init__(self, i, qname, start, parent, raw):
        self.i, self.qname, self.start, self.end, self.parent, self.raw = i, qname, start, None, parent, raw
        self.name = qname.split(":")[-1]
        self.children, self._a = [], None
        # namespace URI bound to the element's prefix (W3C Namespaces in XML 1.0 s.6); None when unbound
        self.ns = None

    @property
    def attrs(self):
        if self._a is None:
            self._a = attrs(self.raw)
        return self._a


def attrs(raw):
    """Attributes by their name as written. A qualified attribute (prefix:name, e.g. a diagnostic in another
    namespace) is kept under its qualified name and never stands in for the unqualified one, whatever the source
    order; the first occurrence of a name wins. Prefix bindings (xmlns:p) stay as written."""
    out = {}
    for m in ATTR.finditer(raw or b""):
        k = m.group(1).decode()
        v = m.group(2) if m.group(2) is not None else m.group(3)
        out.setdefault(k, xml_refs(v.decode("utf-8")))
    return out


def ns_map(els, i):
    """Prefix -> namespace URI in scope at element i (nearest binding wins); default namespace under ""."""
    m, chain = {}, []
    while i >= 0:
        chain.append(i)
        i = els[i].parent
    for j in reversed(chain):
        for k, v in els[j].attrs.items():
            if k == "xmlns":
                m[""] = v
            elif k.startswith("xmlns:"):
                m[k[6:]] = v
    return m


def scan(data):
    """-> (elements, texts). texts are (start, end, element index, is_cdata) for character data inside an element."""
    els, texts, stack = [], [], []
    maps = []  # namespace map in scope for each open element (shared until an element declares xmlns)
    pos = 3 if data.startswith(BOM) else 0  # a byte-order mark is kept in the bytes, outside every element
    try:
        data.decode("utf-8")
    except UnicodeDecodeError as x:
        raise ScanError("not UTF-8 at %d" % x.start)
    for m in TOK.finditer(data, pos):
        if m.start() > pos:
            if stack:
                texts.append((pos, m.start(), stack[-1], False))
            elif data[pos:m.start()].strip():
                raise ScanError("text outside the root at %d" % pos)
        pos = m.end()
        if m.group(1) is not None:
            if stack:
                texts.append((m.start(1), m.end(1), stack[-1], True))
        elif m.group(2) is not None:
            q = m.group(2).decode("utf-8")
            if not stack or els[stack[-1]].qname != q:
                raise ScanError("close tag %s does not match at %d" % (q, m.start()))
            els[stack.pop()].end = m.end()
            maps.pop()
        elif m.group(3) is not None:
            e = El(len(els), m.group(3).decode("utf-8"), m.start(), stack[-1] if stack else -1, m.group(4))
            if e.parent >= 0:
                els[e.parent].children.append(e.i)
            elif any(x.parent < 0 for x in els):
                raise ScanError("second root element at %d" % m.start())
            els.append(e)
            nm = maps[-1] if maps else XML_MAP
            if e.raw and b"xmlns" in e.raw:
                nm = dict(nm)
                for k, v in e.attrs.items():
                    if k == "xmlns":
                        nm[""] = v or None
                    elif k.startswith("xmlns:"):
                        nm[k[6:]] = v or None
            pre = e.qname[:-len(e.name) - 1] if ":" in e.qname else ""
            e.ns = nm.get(pre)
            if m.group(5):
                e.end = m.end()
            else:
                stack.append(e.i)
                maps.append(nm)
    if pos < len(data) and data[pos:].strip():
        raise ScanError("unscanned bytes at %d" % pos)
    if stack:
        raise ScanError("unclosed element %s" % els[stack[-1]].qname)
    if not els:
        raise ScanError("no element")
    return els, texts


def text_of(data, t):
    s = data[t[0]:t[1]].decode("utf-8")
    return s if t[3] else xml_refs(s)


def el_text(data, els, texts_by_el, i):
    """All character data inside element i, in byte (document) order, whatever element owns each piece."""
    e = els[i]
    lo, hi = e.start, e.end
    pieces = []
    stack = [i]
    while stack:
        j = stack.pop()
        pieces.extend(texts_by_el.get(j, ()))
        stack.extend(els[j].children)
    pieces = [t for t in pieces if lo <= t[0] and t[1] <= hi]
    pieces.sort(key=lambda t: t[0])
    return "".join(text_of(data, t) for t in pieces)


_XML_REF = re.compile(r'&(#x[0-9a-fA-F]+|#[0-9]+|amp|lt|gt|quot|apos);')
_XML_NAMES = {'amp': '&', 'lt': '<', 'gt': '>', 'quot': '"', 'apos': "'"}


def xml_refs(text):
    """One pass over XML references in prevalidated publisher XML."""
    def replace(m):
        r = m.group(1)
        if r in _XML_NAMES:
            return _XML_NAMES[r]
        try:
            return chr(int(r[2:], 16) if r.startswith('#x') else int(r[1:]))
        except (ValueError, OverflowError) as exc:
            raise ScanError('bad numeric reference') from exc
    return _XML_REF.sub(replace, text)
