"""Byte-span scanner for publisher XML. Elements keep their byte offsets in the unchanged (unpacked) file, so
nesting and exact rebuild are checked on the bytes. Strict: a close tag that does not match is an error."""
from ..common.xmlspan import BOM, TOK, ScanError, attrs, el_text, ns_map, text_of, xml_refs


class El:
    __slots__ = ("i", "name", "qname", "start", "end", "parent", "raw", "children", "_a", "ns")

    def __init__(self, i, qname, start, parent, raw):
        self.i, self.qname, self.start, self.end, self.parent, self.raw = i, qname, start, None, parent, raw
        self.name = qname.split(":")[-1]
        self.children, self._a = [], None
        self.ns = ""   # namespace URI of the element's name in scope ("" = no namespace), set by scan

    @property
    def attrs(self):
        if self._a is None:
            self._a = attrs(self.raw)
        return self._a


def scan(data):
    """-> (elements, texts). texts are (start, end, element index, is_cdata) for character data inside an element."""
    els, texts, stack = [], [], []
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
        elif m.group(3) is not None:
            e = El(len(els), m.group(3).decode("utf-8"), m.start(), stack[-1] if stack else -1, m.group(4))
            if e.parent >= 0:
                els[e.parent].children.append(e.i)
            elif any(x.parent < 0 for x in els):
                raise ScanError("second root element at %d" % m.start())
            els.append(e)
            if m.group(5):
                e.end = m.end()
            else:
                stack.append(e.i)
    if pos < len(data) and data[pos:].strip():
        raise ScanError("unscanned bytes at %d" % pos)
    if stack:
        raise ScanError("unclosed element %s" % els[stack[-1]].qname)
    if not els:
        raise ScanError("no element")
    bind_names(els)
    return els, texts


XML_NS = "http://www.w3.org/XML/1998/namespace"


def bind_names(els):
    """Namespaces in XML 1.0 sections 5-6: each element's name is identified by the binding in scope (nearest
    xmlns or xmlns:p wins; xmlns="" undeclares the default), not by its spelling. Sets El.ns; an unbound
    prefix gets the marker "unbound:<prefix>". Parents come before children in els."""
    maps = [None] * len(els)
    for e in els:
        m = maps[e.parent] if e.parent >= 0 else {"xml": XML_NS}
        if e.raw and b"xmlns" in e.raw:
            m = dict(m)
            for k, v in e.attrs.items():
                if k == "xmlns":
                    m[""] = v
                elif k.startswith("xmlns:"):
                    m[k[6:]] = v
        maps[e.i] = m
        pre = e.qname.split(":")[0] if ":" in e.qname else ""
        e.ns = m.get(pre, "") if pre == "" else m.get(pre, "unbound:" + pre)
