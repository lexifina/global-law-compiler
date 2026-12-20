"""Keys of the publisher family from the identity core's contract (compiler.ids, identity/1).

The identity core is on main (glc-core-id merged 01:30Z, 16 Dec). compiler/ids is taken from main;
IDS_PIN names the main commit it is read at (its compiler/ids = glc-core-id 6675c9d plus manifest.py).

Mapping onto the contract:
  rendition    keys.rendition_key(expression, "publisher_structured", [(text_sha256, "publisher@<version>")])
  tree         keys.tree_key(work, expression, rendition, {schema, adapter, rules, labels})
  node         keys.node_key(tree, path): the root's path is [], below it the ord of every step
  content      keys.content_key(own words)
  subtree      keys.subtree_key(content, kind, [(child kind, child subtree key)], not_read)
  acquisition  keys.acquisition_key(source sha256, holding, path, "commit" | "release", revision)
Gap (marked): work and expression are this family's provisional names ("w:<cc>/<official id>", the
publisher's date), not registry-minted keys; the registry is not on main. An expression the source
does not date is written "undated".
"""
from __future__ import annotations

import functools
import hashlib
import os
import sys

IDS_PIN = "9499c8f977519c4ae0bcb4434e87d58f23015093"   # main; compiler/ids tracked from main
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from compiler.ids import CONTRACT_VERSION          # noqa: E402  (tracked from main at IDS_PIN)
from compiler.ids import canon as _c, keys as _k   # noqa: E402

REF_SPEC = CONTRACT_VERSION + "@" + IDS_PIN        # manifest key_spec (not the reference profile)
FMT = "publisher_structured"
UNDATED = "undated"
CORE = True


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _files(paths) -> str:
    h = hashlib.sha256()
    for p in paths:
        with open(p, "rb") as f:
            h.update(os.path.basename(p).encode() + b"\0" + f.read() + b"\0")
    return h.hexdigest()


@functools.lru_cache(maxsize=8)
def build_spec_digests(adapter_impl: str, parser: str, label_spec: str) -> dict:
    """The four digests of table 30. schema: the core schema text files of this commit;
    adapter: the family's code digest (adapter.IMPL); rules: the parser name with its profile;
    labels: the family's label grammar."""
    sdir = os.path.join(_ROOT, "schema", "core")
    sch = _files(sorted(os.path.join(sdir, f) for f in os.listdir(sdir))) if os.path.isdir(sdir) \
        else _sha(b"schema:absent")
    return dict(schema=sch, adapter=adapter_impl, rules=_sha(parser.encode("utf-8")),
                labels=_sha(label_spec.encode("utf-8")))


def recipe(parser: str) -> str:
    """name@version as the contract writes a recipe: the adapter's parser name "publisher-<profile>-<version>"
    -> "publisher-<profile>@<version>"."""
    if "@" in parser:
        return parser
    name, _, ver = parser.rpartition("-")
    if not name or not ver:
        raise ValueError("parser name without a version: " + parser)
    return name + "@" + ver


def expression(e) -> str:
    return e if isinstance(e, str) and e.strip() else UNDATED


def rendition_id(expr: str, text_sha256: str, parser: str, work: str = None) -> str:
    """FLAG-10223: the provisional expression name is scoped by its work, so the same path and the same words
    in two holdings (two works) are two renditions. Gap (marked): a registry-minted expression key, which is
    work-scoped by construction, replaces this once the expression registry runs."""
    e = expression(expr)
    return _k.rendition_key(e if work is None else work + "@" + e, FMT, [(text_sha256, recipe(parser))])


def tree_id(work: str, expr: str, rendition: str, digests: dict) -> str:
    return _k.tree_key(work, expression(expr), rendition, {f: digests[f] for f in _k.BUILD_SPEC_FIELDS})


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


def acquisition_id(source_sha256: str, holding: str, path: str, revision: str | None,
                   manifest_sha256: str | None) -> str:
    """A corpus commit when the holding has one; else the release (the manifest file's hash)."""
    if revision:
        return _k.acquisition_key(source_sha256, holding, path, "commit", revision)
    return _k.acquisition_key(source_sha256, holding, path, "release", manifest_sha256 or "unreleased")


def check_runtime() -> None:
    _c.check_runtime()
