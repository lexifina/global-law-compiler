"""Keys of this family from the identity core's contract (compiler.ids, identity/1).

The identity core is imported from the tracked compiler.ids package at IDS_PIN.
fetch_ids.sh verifies this pin without modifying shared files.

Mapping onto the contract:
  rendition  keys.rendition_key(expression, "marked_text", [(text_sha256, "repoact@<version>")])
  tree       keys.tree_key(work, expression, rendition, {schema, adapter, rules, labels})
  node       keys.node_key(tree, path): the root's path is [], below it the ord of every step
  content    keys.content_key(own words)
  subtree    keys.subtree_key(content, kind, [(child kind, child subtree key)], not_read)
Gap (marked): work and expression are this family's provisional names ("w:<unit>/<act>",
"current"), not registry-minted keys; the registry is not on main.
"""
from __future__ import annotations

import functools
import hashlib
import os
import sys

IDS_PIN = "3cc461450a9f9aa1f05f74bb4c2c2304caea2fed"   # keys/1 (KEYS_PIN.md)
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from compiler.ids import CONTRACT_VERSION          # noqa: E402
from compiler.ids import canon as _c, keys as _k   # noqa: E402

REF_SPEC = CONTRACT_VERSION + "@" + IDS_PIN        # manifest key_spec (not the reference profile)
FMT = "marked_text"
CORE = True


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _files(paths) -> str:
    h = hashlib.sha256()
    for p in paths:
        h.update(os.path.basename(p).encode() + b"\0" + open(p, "rb").read() + b"\0")
    return h.hexdigest()


def build_spec_digests(adapter_impl: str, parser: str, rules_files, label_spec: str) -> dict:
    return dict(_spec(adapter_impl, parser, tuple(rules_files), label_spec))


@functools.lru_cache(maxsize=8)
def _spec(adapter_impl, parser, rules_files, label_spec):
    """The four digests of table 30. schema: the core schema text files of this commit;
    adapter: the family's code digest; rules: the parser name and the lint splitter files it
    reads; labels: the family's label rules (title forms, annex words, repealed markers)."""
    sdir = os.path.join(_ROOT, "schema", "core")
    sch = _files(sorted(os.path.join(sdir, f) for f in os.listdir(sdir))) if os.path.isdir(sdir) \
        else _sha(b"schema:absent")
    return dict(schema=sch, adapter=adapter_impl,
                rules=_sha(parser.encode() + b"\0" + _files(rules_files).encode()),
                labels=_sha(label_spec.encode("utf-8")))


def recipe(parser: str) -> str:
    """name@version as the contract writes a recipe: "repoact/0.1.0" -> "repoact@0.1.0"."""
    return parser if "@" in parser else parser.replace("/", "@", 1)


def rendition_id(expression: str, text_sha256: str, parser: str) -> str:
    return _k.rendition_key(expression, FMT, [(text_sha256, recipe(parser))])


def tree_id(work: str, expression: str, rendition: str, digests: dict) -> str:
    return _k.tree_key(work, expression, rendition, {f: digests[f] for f in _k.BUILD_SPEC_FIELDS})


def node_key(tree: str, path) -> str:
    """path as the adapter builds it: [1] for the root, [1, ord, ...] below; the contract's root is []."""
    p = list(path)
    if not p or p[0] != 1:
        raise ValueError("adapter paths start at the root ord 1")
    return _k.node_key(tree, p[1:])


def pexpr_key(enacted: str) -> str:
    """Expression key of a provision: its enacted words (own label, notes and furniture left out)."""
    return _k.pexpr_key(enacted)


def content_key(own_words: str) -> str:
    return _k.content_key(own_words)


def subtree_key(ckey: str, unread: bool, children, kind: str) -> str:
    """children: (kind, ord, subtree key) in ord order; the contract hashes (kind, subtree key)."""
    return _k.subtree_key(ckey, kind, [(k, s) for k, _o, s in children], not_read=bool(unread))


def check_runtime() -> None:
    _c.check_runtime()
