"""Keys of the Polish family from the identity core contract (compiler.ids, identity/1).

The identity core is not on main yet. Until it merges, its package at the pinned commit is
fetched UNTRACKED into the clone (compiler/frontends/pl_prov/fetch_ids.sh, IDS_PIN) and
imported from there; nothing of it is committed on this branch.

Mapping onto the contract:
  rendition  keys.rendition_key(expression, "marked_text", [(text_sha256, "pl_prov@<version>")])
  tree       keys.tree_key(work, expression, rendition, {schema, adapter, rules, labels})
  node       keys.node_key(tree, path): the root is the empty path; below it the ord of
             every step (the root's own ord 1 is never part of a path)
  content    keys.content_key(own words)
  subtree    keys.subtree_key(content, kind, [(child kind, child subtree key)], not_read)
Gap (marked): work and expression are this family's provisional names, not registry-minted
keys; the registry is not on main.
"""
from __future__ import annotations

import functools
import hashlib
import os
import sys

IDS_PIN = "6675c9d3df66487db15295d4ee920ee578570330"
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from compiler.ids import CONTRACT_VERSION          # noqa: E402  (untracked copy at IDS_PIN)
from compiler.ids import keys as _k                # noqa: E402

REF_SPEC = CONTRACT_VERSION + "@" + IDS_PIN        # manifest key_spec (not the reference profile)
FMT = "marked_text"
CORE = True


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _files(paths) -> str:
    h = hashlib.sha256()
    for p in paths:
        with open(p, "rb") as fh:
            h.update(os.path.basename(p).encode() + b"\0" + fh.read() + b"\0")
    return h.hexdigest()


@functools.lru_cache(maxsize=8)
def build_spec_digests(adapter_impl: str, parser: str, rules: str, label_spec: str) -> dict:
    """The four digests of table 30. schema: the core schema text files of this commit;
    adapter: the family's code digest; rules: the parser name and its effect grammar text;
    labels: the family's label rules (heading forms, repealed and omitted markers)."""
    sdir = os.path.join(_ROOT, "schema", "core")
    sch = _files(sorted(os.path.join(sdir, f) for f in os.listdir(sdir))) if os.path.isdir(sdir) \
        else _sha(b"schema:absent")
    return dict(schema=sch, adapter=adapter_impl,
                rules=_sha(parser.encode() + b"\0" + rules.encode("utf-8")),
                labels=_sha(label_spec.encode("utf-8")))


def recipe(parser: str) -> str:
    """name@version as the contract writes a recipe: "pl_prov-1" -> "pl_prov@1"."""
    if "@" in parser:
        return parser
    name, _, ver = parser.rpartition("-")
    return name + "@" + ver if name and ver else parser + "@0"


def rendition_id(expression: str, text_sha256: str, parser: str) -> str:
    return _k.rendition_key(expression, FMT, [(text_sha256, recipe(parser))])


def tree_id(work: str, expression: str, rendition: str, digests: dict) -> str:
    return _k.tree_key(work, expression, rendition, {f: digests[f] for f in _k.BUILD_SPEC_FIELDS})


def node_key(tree: str, path) -> str:
    """path as the adapter builds it: [1] for the root, [1, ord, ...] below; the contract's
    root is [], so the leading root ord is dropped."""
    p = list(path)
    if not p or p[0] != 1:
        raise ValueError("adapter paths start at the root ord 1")
    return _k.node_key(tree, p[1:])


def content_key(own_words: str) -> str:
    return _k.content_key(own_words)


def subtree_key(ckey: str, unread: bool, children, kind: str) -> str:
    """children: (kind, ord, subtree key) in ord order; the contract hashes (kind, subtree key)."""
    return _k.subtree_key(ckey, kind, [(k, s) for k, _o, s in children], not_read=bool(unread))
