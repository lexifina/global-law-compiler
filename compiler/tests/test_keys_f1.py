"""F1 vectors for the content and subtree keys (decision S1), independent of any author's code.

Relations, not hash values, so they hold for any conforming encoding (glc-s1-ref-v1 here;
the same vectors are run against an author's key functions once a revision is posted)."""
import unicodedata
import pytest
from glcv import keys

EQUAL = [
    ("e\u0301", "\u00e9"),            # NFC: decomposed and composed e-acute
    ("a\u00a0b", "a b"),              # U+00A0 is White_Space: collapses
    ("a \t\n b", "a b"),              # runs collapse to one space
    ("  a b  ", "a b"),               # ends trimmed
    ("a\u3000b", "a b"), ("a\u2028b", "a b"), ("a\u0085b", "a b"), ("a\u202fb", "a b"),
]
DIFFERENT = [
    ("a\u001cb", "a b"),              # U+001C is not White_Space: kept (Python's \s would collapse it)
    ("a\u001fb", "a b"),
    ("a\u200bb", "a b"),              # zero width space is not White_Space
    ("Abc", "abc"),                   # case kept
    ("a, b", "a b"),                  # punctuation kept
    ("\u212b", "A\u030a\u0301"),      # different letters after NFC
]

def test_unicode_version_pinned():
    assert keys.UNICODE_VERSION == unicodedata.unidata_version == "15.0.0"

@pytest.mark.parametrize("a,b", EQUAL)
def test_content_key_equal(a, b):
    assert keys.content_key(a) == keys.content_key(b)

@pytest.mark.parametrize("a,b", DIFFERENT)
def test_content_key_different(a, b):
    assert keys.content_key(a) != keys.content_key(b)

def test_evidence_bytes_not_normalised():
    s = "a\u00a0\u00a0b"
    keys.content_key(s)
    assert s == "a\u00a0\u00a0b"

C = keys.content_key("x")
K1 = keys.content_key("one"); K2 = keys.content_key("two")
S1 = keys.subtree_key(K1, False, []); S2 = keys.subtree_key(K2, False, [])

def test_subtree_child_order_matters():
    a = keys.subtree_key(C, False, [("point", "1", S1), ("point", "2", S2)])
    b = keys.subtree_key(C, False, [("point", "1", S2), ("point", "2", S1)])
    assert a != b

def test_subtree_child_role_matters():
    a = keys.subtree_key(C, False, [("point", "1", S1)])
    b = keys.subtree_key(C, False, [("paragraph", "1", S1)])
    assert a != b

def test_subtree_missing_marker_matters():
    assert keys.subtree_key(C, True, []) != keys.subtree_key(C, False, [])

def test_subtree_no_concatenation_collision():
    a = keys.subtree_key(C, False, [("ab", "1", S1)])
    b = keys.subtree_key(C, False, [("a", "b1", S1)])
    assert a != b

def test_subtree_deterministic():
    ch = [("point", "1", S1)]
    assert keys.subtree_key(C, False, ch) == keys.subtree_key(C, False, list(ch))
