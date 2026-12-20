"""Keys of this family from the identity core's contract (compiler.ids, identity/1).

The identity core is on main (glc-core-id 95b771bc merged at main c60e59fd, 16 Dec); compiler/ids is
imported from the tracked main copy. IDS_PIN names the main commit whose compiler/ids tree
(d2b36355b8f0) the keys are computed with; keys.py (blob ef9cb790) is the same as at 97e42aad.

Mapping onto the contract:
  rendition  keys.rendition_key(expression, "marked_text", [(text_sha256, "gazette@<version>")])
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
import pathlib
import sys

IDS_PIN = "c60e59fd418ea62772caaee6437e8d972193f0ea"     # main, compiler/ids tree d2b36355b8f0
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from compiler.ids import CONTRACT_VERSION          # noqa: E402  (main, at IDS_PIN)
from compiler.ids import canon as _c, keys as _k   # noqa: E402

REF_SPEC = CONTRACT_VERSION + "@" + IDS_PIN        # manifest key_spec (not the reference profile)
FMT = "marked_text"
CORE = True


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _files(paths) -> str:
    h = hashlib.sha256()
    for p in paths:
        h.update(os.path.basename(p).encode() + b"\0" + pathlib.Path(p).read_bytes() + b"\0")
    return h.hexdigest()


def build_spec_digests(adapter_impl: str, parser: str, rules_files, label_spec: str) -> dict:
    return dict(_spec(adapter_impl, parser, tuple(rules_files), label_spec))


@functools.lru_cache(maxsize=8)
def _spec(adapter_impl, parser, rules_files, label_spec):
    """The four digests of table 30. schema: the core schema text files of this commit;
    adapter: the family's code digest; rules: the parser name and the lint splitter files it
    reads (split.py, desig.py); labels: the family label rules (key list, body heads, annex words, repealed markers)."""
    sdir = os.path.join(_ROOT, "schema", "core")
    sch = _files(sorted(os.path.join(sdir, f) for f in os.listdir(sdir))) if os.path.isdir(sdir) \
        else _sha(b"schema:absent")
    return dict(schema=sch, adapter=adapter_impl,
                rules=_sha(parser.encode() + b"\0" + _files(rules_files).encode()),
                labels=_sha(label_spec.encode("utf-8")))


def recipe(parser: str) -> str:
    """name@version as the contract writes a recipe: "gazette/0.1.0" -> "gazette@0.1.0"."""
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


def content_key(own_words: str) -> str:
    return _k.content_key(own_words)


def subtree_key(ckey: str, unread: bool, children, kind: str) -> str:
    """children: (kind, ord, subtree key) in ord order; the contract hashes (kind, subtree key)."""
    return _k.subtree_key(ckey, kind, [(k, s) for k, _o, s in children], not_read=bool(unread))


def check_runtime() -> None:
    _c.check_runtime()
