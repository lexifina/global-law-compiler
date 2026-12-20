"""Reference key functions (decision S1) and the whitespace rule.

The harness checks keys in two ways:
 * encoding-independent consistency (always): equal normalised own words <=> equal content_key;
   equal (content_key, unread mark, children's kind/ord/subtree_key) <=> equal subtree_key;
   (tree_id, ord path) -> node_key one-to-one; (rendition, build_spec) -> tree_id one-to-one;
 * exact recompute (only when manifest key_spec == REF_SPEC): the functions below.
"""
import hashlib, re, unicodedata

REF_SPEC = "glc-s1-ref-v1"
UNICODE_VERSION = unicodedata.unidata_version
# Unicode White_Space property (PropList.txt, Unicode 15.0), pinned. Python's \s is wider:
# it also matches U+001C..U+001F, which are not White_Space and are kept.
WHITE_SPACE = ("\u0009\u000a\u000b\u000c\u000d\u0020\u0085\u00a0\u1680"
               "\u2000-\u200a\u2028\u2029\u202f\u205f\u3000")
_WS = re.compile("[" + WHITE_SPACE + "]+")

def norm_words(s):
    return _WS.sub(" ", unicodedata.normalize("NFC", s)).strip(" ")

def _b(p):
    return p if isinstance(p, bytes) else str(p).encode("utf-8")

def lp(*parts):
    return b"".join(len(_b(p)).to_bytes(8, "big") + _b(p) for p in parts)

def h(prefix, data):
    return prefix + hashlib.sha256(data).hexdigest()

def node_key(tree_id, ord_path):
    return h("n:", lp("glc-node-v1", tree_id, *ord_path))

def content_key(own_words):
    return h("c:", norm_words(own_words).encode("utf-8"))

def subtree_key(ckey, unread, children):
    """children: list of (kind, ord, subtree_key) in ord order."""
    parts = ["glc-subtree-v1", ckey, "1" if unread else "0"]
    for k, o, s in children:
        parts += [k, o, s]
    return h("s:", lp(*parts))

def tree_id(work, expression, rendition, digests):
    parts = ["glc-tree-v1", work, expression, rendition]
    for name in sorted(digests):
        parts += [name, digests[name]]
    return h("t:", lp(*parts))
