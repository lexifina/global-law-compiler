"""Keys of this family from the identity core contract (compiler.ids, identity/1).

The identity core is merged into main (glc-core-id 95b771bc, main c60e59fd); this branch takes
compiler/ids from main at IDS_PIN. compiler/ids/keys.py and canon.py there are byte-identical to the
earlier pin 9499c8f (git diff 9499c8f IDS_PIN -- compiler/ids/keys.py compiler/ids/canon.py is empty;
only manifest, resolver and crosswalk changed), so no node key changes.

Mapping onto the contract:
  acquisition acquisition_key(source_sha256, holding, path, "retrieved_at", retrieved_at)
  rendition  rendition_key(expression, "print_text_layer", [(text_sha256, "pdffam@<version>")])
  tree       tree_key(work, expression, rendition, {schema, adapter, rules, labels})
  node       node_key(tree, path): the root path is [], below it the ord of every step
  content    content_key(own words)
  subtree    subtree_key(content, kind, [(child kind, child subtree key)], not_read)
Gap (marked): work and expression are this family's provisional names ("w:<unit>/<file>",
"e:<unit>/<file>@src-<sha16>"), not registry-minted keys; the registry is not on main.
"""
from __future__ import annotations

import functools
import hashlib
import os
import sys

IDS_PIN = "c60e59fd418ea62772caaee6437e8d972193f0ea"   # main, identity core merged
IDS_PREVIOUS_PIN = "9499c8f977519c4ae0bcb4434e87d58f23015093"
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from compiler.ids import CONTRACT_VERSION          # noqa: E402  (tracked, from main at IDS_PIN)
from compiler.ids import canon as _c, keys as _k   # noqa: E402

REF_SPEC = CONTRACT_VERSION + "@" + IDS_PIN
FMT = "print_text_layer"
CORE = True
BUILD_SPEC_FIELDS = _k.BUILD_SPEC_FIELDS


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


@functools.lru_cache(maxsize=1)
def schema_digest() -> str:
    sdir = os.path.join(_ROOT, "schema", "core")
    if not os.path.isdir(sdir):
        return _sha(b"schema:absent")
    h = hashlib.sha256()
    for f in sorted(os.listdir(sdir)):
        with open(os.path.join(sdir, f), "rb") as fh:
            h.update(f.encode() + b"\0" + fh.read() + b"\0")
    return h.hexdigest()


def build_spec_digests(adapter_impl: str, parser: str, extractor: str, grammar: str) -> dict:
    """The four digests of table 30. schema: core schema text files of this commit; adapter: the
    family code digest; rules: parser name and text extractor recipe; labels: the label grammar."""
    return dict(schema=schema_digest(), adapter=adapter_impl,
                rules=_sha((parser + "\0" + extractor).encode("utf-8")),
                labels=_sha(grammar.encode("utf-8")))


def enacted_text(texts: dict, spans) -> str:
    """Contract enacted text of a provision from its ordered spans [(text_sha256, start, end)]."""
    return _k.enacted_text(texts, spans)


def pexpr_key(enacted: str) -> str:
    """Contract expression key (e:) of a provision's enacted words."""
    return _k.pexpr_key(enacted)


def recipe(parser: str) -> str:
    """name@version: "pdffam-0.1.0" -> "pdffam@0.1.0"."""
    if "@" in parser:
        return parser
    name, _, ver = parser.rpartition("-")
    return name + "@" + ver


def acquisition_id(source_sha256: str, holding: str, path: str, retrieved_at: str) -> str:
    """Table 31 key from the core: (bytes, holding, path, retrieval time). Every acquisition of this
    family carries a UTC retrieval time (stated, or the held copy mtime with ext.retrieval_basis)."""
    return _k.acquisition_key(source_sha256, holding, path, "retrieved_at", retrieved_at)


def rendition_id(expression: str, text_sha256: str, parser: str) -> str:
    return _k.rendition_key(expression, FMT, [(text_sha256, recipe(parser))])


def tree_id(work: str, expression: str, rendition: str, digests: dict) -> str:
    return _k.tree_key(work, expression, rendition, {f: digests[f] for f in BUILD_SPEC_FIELDS})


def node_key(tree: str, path) -> str:
    """path as the adapter builds it: [1] for the root, [1, ord, ...] below; the contract root is []."""
    p = list(path)
    if not p or p[0] != 1:
        raise ValueError("adapter paths start at the root ord 1")
    return _k.node_key(tree, p[1:])


def content_key(own_words: str) -> str:
    return _k.content_key(own_words)


def subtree_key(ckey: str, unread: bool, children, kind: str) -> str:
    """children: (kind, ord, subtree key) in ord order; the contract hashes (kind, subtree key)."""
    return _k.subtree_key(ckey, kind, [(k, s) for k, _o, s in children], not_read=bool(unread))


def check_runtime() -> None:
    _c.check_runtime()
