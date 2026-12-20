"""The hashed keys of the contract. Minted keys (work, expression, provision) come only
from the registry (registry.py); nothing here can make one. Every ordered argument is
frozen into a tuple once, then checked and hashed from that same tuple, so a one-pass
iterable gives the same key as a list."""
import unicodedata

from .canon import IdentityError, hashed_key, is_key, is_sha256, norm_text, ordered, sha256_hex

FORMATS = ("publisher_structured", "web_page", "print_text_layer", "print_read_from_image",
           "marked_text", "plain_text")
REVISION_KINDS = ("commit", "release", "retrieved_at")
BUILD_SPEC_FIELDS = ("schema", "adapter", "rules", "labels")


_frozen = ordered


def _text(v, code, what):
    if type(v) is not str or not v:
        raise IdentityError(code, what + " is a non-empty string")
    return v


def source_key(data):
    """Table 1: SHA-256 of the bytes exactly as received."""
    return sha256_hex(data)


def text_key(text_bytes):
    """Table 2: SHA-256 of one extracted text. The text must be UTF-8, NFC, line ends LF."""
    try:
        s = bytes(text_bytes).decode("utf-8")
    except UnicodeDecodeError as e:
        raise IdentityError("text_not_utf8", str(e))
    if "\r" in s:
        raise IdentityError("text_line_ends", "line ends must be one line feed")
    if not unicodedata.is_normalized("NFC", s):
        raise IdentityError("text_not_nfc")
    return sha256_hex(text_bytes)


def acquisition_key(source_sha256, holding, path, revision_kind, revision):
    """Table 31: how the bytes reached us. Equal bytes from two origins are two rows."""
    if not is_sha256(source_sha256):
        raise IdentityError("bad_source_key")
    if revision_kind not in REVISION_KINDS:
        raise IdentityError("bad_revision", "commit, release or retrieval time is required")
    _text(revision, "bad_revision", "the revision")
    _text(holding, "bad_acquisition", "the holding")
    _text(path, "bad_acquisition", "the path")
    return hashed_key("acquisition", [source_sha256, holding, path, revision_kind, revision])


def rendition_key(expression_id, fmt, components):
    """Table 29. components: ordered list of (text_sha256, recipe), recipe = name@version
    with the configuration digest. Order is part of the key; a changed recipe is a new key."""
    if fmt not in FORMATS:
        raise IdentityError("bad_format", str(fmt))
    _text(expression_id, "bad_expression_key", "the expression key")
    comps = tuple(_frozen(c, "bad_component", "each component is (text hash, name@version)")
                  for c in _frozen(components, "no_components", "components are an ordered list"))
    if not comps:
        raise IdentityError("no_components")
    parts = [expression_id, fmt]
    for comp in comps:
        if len(comp) != 2 or not is_sha256(comp[0]) or type(comp[1]) is not str \
                or not all(comp[1].partition("@")[::2]):
            raise IdentityError("bad_component", "each component is (text hash, name@version)")
        parts += [comp[0], comp[1]]
    return hashed_key("rendition", parts)


def tree_key(work_key, expression_id, rendition_id, build_spec):
    """Table 30: the tree namespace. Only the four digests of the build specification
    enter it: no time stamp, run key or output hash can be passed."""
    if type(build_spec) is not dict or set(build_spec) != set(BUILD_SPEC_FIELDS):
        raise IdentityError("tree_key_field", "build_spec holds exactly: " + ", ".join(BUILD_SPEC_FIELDS))
    if not all(is_sha256(build_spec[f]) for f in BUILD_SPEC_FIELDS):
        raise IdentityError("tree_key_field", "each build_spec value is a digest")
    if not is_key(rendition_id, "rendition"):
        raise IdentityError("bad_rendition_key")
    _text(work_key, "bad_work_key", "the work key")
    _text(expression_id, "bad_expression_key", "the expression key")
    return hashed_key("tree", [work_key, expression_id, rendition_id] + [build_spec[f] for f in BUILD_SPEC_FIELDS])


def node_key(tree, path):
    """Table 3: occurrence key. path = `ord` of every step from the root (root: empty).
    Never cited downstream: it changes with every build."""
    if not is_key(tree, "tree"):
        raise IdentityError("bad_tree_key")
    path = _frozen(path, "bad_ord", "the path is the ordered list of ord values")
    for o in path:
        if type(o) is not int or o < 1:
            raise IdentityError("bad_ord", "ord is an integer from 1")
    return hashed_key("node", (tree,) + path)


def content_key(own_words):
    """Table 3: the node's own words, normalised. For comparison only."""
    return hashed_key("content", [norm_text(own_words)])


def subtree_key(content, kind, children, not_read=False):
    """Table 3: own words with kinds, order and subtree keys of the children."""
    if not is_key(content, "content"):
        raise IdentityError("bad_content_key")
    _text(kind, "bad_kind", "the kind")
    if type(not_read) is not bool:
        raise IdentityError("bad_part", "not_read is true or false")
    kids = tuple(_frozen(c, "bad_child", "each child is (kind, subtree key)")
                 for c in _frozen(children, "bad_child", "children are an ordered list"))
    parts = [content, kind, "not_read" if not_read else "read"]
    for child in kids:
        if len(child) != 2 or type(child[0]) is not str or not child[0] or not is_key(child[1], "subtree"):
            raise IdentityError("bad_child", "each child is (kind, subtree key)")
        parts += [child[0], child[1]]
    return hashed_key("subtree", parts)


def enacted_text(texts, spans):
    """The enacted words of a provision from its ordered spans (text_sha256, start, end):
    its own label and every editorial or furniture part left out by the caller. Touching
    spans are joined first, so the result does not depend on where a parser cut. Each
    span is checked by the span rule (registered text, integers, range, UTF-8 boundary);
    an empty span is checked and then left out, so it never adds a word boundary. Spans
    that do not touch are separated by one boundary. No span at all gives the empty text."""
    from .spans import check_span
    frozen = tuple(_frozen(s, "span_form", "a span is (text hash, start, end)")
                   for s in _frozen(spans, "span_form", "spans are an ordered list"))
    merged = []
    for span in frozen:
        if len(span) != 3:
            raise IdentityError("span_form", "a span is (text hash, start, end)")
        check_span(span, texts)
        th, a, b = span
        if a == b:
            continue  # checked above, then left out: no words, so no word boundary
        if merged and merged[-1][0] == th and merged[-1][2] == a:
            merged[-1][2] = b
        else:
            merged.append([th, a, b])
    return norm_text("\n".join(bytes(texts[th][a:b]).decode("utf-8") for th, a, b in merged))


def pexpr_key(enacted):
    """IDENTITY.md expression key: hash of the provision's normalised enacted text in one
    version. Equal words give equal keys in any act; it never names a provision alone,
    and it names words, not legal effect (see IDENTITY.md, "What the pair does not say")."""
    return hashed_key("pexpr", [norm_text(enacted)])


def run_key(schema_version, adapter, grammars, source_set):
    for v, what in ((schema_version, "the schema version"), (adapter, "the adapter"),
                    (grammars, "the grammar digest"), (source_set, "the source set digest")):
        _text(v, "bad_run", what)
    return hashed_key("run", [schema_version, adapter, grammars, source_set])
