"""C01 replay text and byte-span helpers shared by the line-based frontends.

One version of code that ten frontends each carry (see the cookbook entry
"replay text"). Behaviour is byte-identical to the frontend copies; the tests
in compiler/tests/common/test_replay_text.py pin that equivalence.

  as_text(data)            UTF-8 source -> indexed text: CR LF / CR made LF, then NFC.
  trim_span(A, s, e, ...)  shrink [s, e) of bytes A to non-blank bytes; None when blank.
  atomic_write_text(p, t)  write UTF-8 text to p via p + ".tmp" and os.replace.

Line starts: use frontends.common.line_coordinates (mode "lf" for text from
as_text, mode "index" where the legacy index split with str.splitlines).
"""
import os
import unicodedata

# Blank byte sets. LF_BLANK: the gazette / landact / landprov copies.
# INDEX_BLANK: the repoact / repo_prov copies (form feed and the
# file/group/record separators that str.splitlines treats as line ends).
LF_BLANK = frozenset(b" \n\t")
INDEX_BLANK = frozenset(b" \n\t\v\f\x1c\x1d\x1e")


def as_text(data: bytes) -> bytes:
    """The text a tree indexes: NFC of the UTF-8 source with CR LF and CR made LF.

    Strict UTF-8: invalid bytes raise UnicodeDecodeError (the caller holds the
    file as unparsed rather than guessing an encoding).
    """
    s = data.decode("utf-8")
    return unicodedata.normalize("NFC", s.replace("\r\n", "\n").replace("\r", "\n")).encode("utf-8")


def trim_span(A: bytes, s: int, e: int, blank=LF_BLANK):
    """Shrink [s, e) of A to its non-blank bytes; None when nothing is left."""
    while s < e and A[s] in blank:
        s += 1
    while e > s and A[e - 1] in blank:
        e -= 1
    return (s, e) if s < e else None


def atomic_write_text(path, text: str) -> None:
    """Write text (UTF-8) so a reader never sees a partial file."""
    tmp = os.fspath(path) + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)
