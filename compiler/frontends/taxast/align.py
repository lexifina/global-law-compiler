"""Proved alignment between a source file's bytes and its extracted text.

Extracted text (core table 2) = the source decoded as UTF-8, line ends CRLF and CR as LF,
Unicode NFC. Offsets in both are UTF-8 bytes. Upstream spans are byte offsets in the raw
file. The text is built piece by piece: ASCII runs are copied, each CR LF or CR becomes LF,
each run of non-ASCII characters, with the one ASCII character before it (an ASCII letter
can take a combining mark), is normalised on its own. An ASCII character is never the
second element of a composition, so the concatenation must equal NFC of the
whole text; the constructor checks that equality and refuses the alignment if it fails.
A raw offset maps only at a piece boundary, or inside a piece normalisation left unchanged.
A leading byte order mark is kept as text (it is part of the received bytes).
"""
import bisect
import hashlib
import re
import unicodedata

PIECE = re.compile(r"\r\n?|[\x00-\x0c\x0e-\x7f]?[^\x00-\x7f]+")


class Unaligned(Exception):
    pass


class Alignment:
    def __init__(self, raw: bytes):
        self.raw = raw
        try:
            s = raw.decode("utf-8")
        except UnicodeDecodeError as e:
            raise Unaligned("source not UTF-8 at byte %d" % e.start)
        self.events = []  # (raw_start, raw_end, text_start, text_end, unchanged)
        out = []
        rpos = tpos = 0
        cpos = 0
        for m in PIECE.finditer(s):
            a, b = m.span()
            if a > cpos:
                chunk = s[cpos:a].encode("utf-8")
                out.append(chunk); rpos += len(chunk); tpos += len(chunk)
            piece = m.group()
            rb = piece.encode("utf-8")
            tb = b"\n" if piece[0] == "\r" else unicodedata.normalize("NFC", piece).encode("utf-8")
            self.events.append((rpos, rpos + len(rb), tpos, tpos + len(tb), rb == tb))
            out.append(tb); rpos += len(rb); tpos += len(tb)
            cpos = b
        if cpos < len(s):
            chunk = s[cpos:].encode("utf-8")
            out.append(chunk); rpos += len(chunk); tpos += len(chunk)
        self.text = b"".join(out)
        whole = unicodedata.normalize("NFC", s.replace("\r\n", "\n").replace("\r", "\n")).encode("utf-8")
        if whole != self.text:
            raise Unaligned("piecewise text differs from NFC of the whole")
        self.identity = all(e[4] for e in self.events)
        self.starts = [e[0] for e in self.events]
        self.tstarts = [e[2] for e in self.events]
        self.text_sha256 = hashlib.sha256(self.text).hexdigest()

    def map(self, r):
        """Raw byte offset -> text byte offset; raises Unaligned."""
        if r < 0 or r > len(self.raw):
            raise Unaligned("offset %d outside file" % r)
        if r < len(self.raw) and (self.raw[r] & 0xC0) == 0x80:
            raise Unaligned("offset %d inside a UTF-8 character" % r)
        i = bisect.bisect_right(self.starts, r) - 1
        if i < 0:
            return r
        rs, re_, ts, te, same = self.events[i]
        if r >= re_:
            return te + (r - re_)
        if r == rs:
            return ts
        if same:
            return ts + (r - rs)
        raise Unaligned("offset %d inside a piece changed by normalisation" % r)

    def unmap(self, t):
        """Text byte offset -> raw byte offset (inverse of map on mapped offsets)."""
        i = bisect.bisect_right(self.tstarts, t) - 1
        if i < 0:
            return t
        rs, re_, ts, te, same = self.events[i]
        if t >= te:
            return re_ + (t - te)
        if t == ts:
            return rs
        if same:
            return rs + (t - ts)
        raise Unaligned("text offset %d inside a changed piece" % t)

    def map_line_end(self, r, end=False):
        """A raw offset between the CR and the LF of one CR LF. As a span start it maps to
        the text offset before the LF (the piece raw[r:] begins with that LF). As a span
        end (end=True) it maps to the offset after the LF: the received prefix raw[:r] ends
        with a lone CR, which the line-end rule reads as one LF, so the end is the length
        of the normalised prefix. Any other offset: map()."""
        i = bisect.bisect_right(self.starts, r) - 1
        if i >= 0:
            rs, re_, ts, te, same = self.events[i]
            if r == rs + 1 and re_ == rs + 2 and self.raw[rs:re_] == b"\r\n":
                return te if end else ts
        return self.map(r)
