"""Keys of this family from the identity core's contract (compiler.ids, identity/1).

The identity core is not on main yet. Until it merges, its package at the pinned commit is fetched
UNTRACKED into the clone (compiler/frontends/landact/fetch_ids.sh, pin IDS_PIN) and imported from
there; nothing of it is committed on this branch.

Mapping onto the contract:
  rendition  keys.rendition_key(expression, "marked_text", [(text_sha256, "landact@<version>")])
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

IDS_PIN = "97e42aad3cd9de74dd704ed90738f0651e7b2425"   # keys/1 (KEYS_PIN.md); same functions as 6675c9d
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from compiler.ids import CONTRACT_VERSION          # noqa: E402  (untracked copy at IDS_PIN)
from compiler.ids import canon as _c, keys as _k   # noqa: E402
from compiler.ids import resolver as _r            # noqa: E402
KEY_VERSION = "keys/1"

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


def schema_files():
    """Require the nine core schema parts even when staging outside a clone."""
    sdir = os.path.join(_ROOT, 'schema', 'core')
    required = ('01_source.txt', '02_node.txt', '03_docs.txt', '04_time.txt', '05_rel.txt',
                '06_effect.txt', '07_prov.txt', '08_jud.txt', '09_added.txt')
    for name in required:
        p = os.path.join(sdir, name)
        if not os.path.isfile(p) or not os.path.getsize(p):
            raise FileNotFoundError('Missing or empty schema/core/' + name)
    return sorted(os.path.join(sdir, f) for f in os.listdir(sdir) if f.endswith('.txt'))


def build_spec_digests(adapter_impl: str, parser: str, rules_files, label_spec: str) -> dict:
    return dict(_spec(adapter_impl, parser, tuple(rules_files), label_spec))


@functools.lru_cache(maxsize=8)
def _spec(adapter_impl, parser, rules_files, label_spec):
    """The four digests of table 30. schema: the core schema text files of this commit;
    adapter: the family's code digest; rules: the parser name and the lint splitter files it
    reads; labels: the family's label rules (title forms, annex words, repealed markers)."""
    sch = _files(schema_files())
    return dict(schema=sch, adapter=adapter_impl,
                rules=_sha(parser.encode() + b"\0" + _files(rules_files).encode()),
                labels=_sha(label_spec.encode("utf-8")))


def recipe(parser: str) -> str:
    """name@version as the contract writes a recipe: "landact/0.1.0" -> "landact@0.1.0"."""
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


def pexpr_span(text_sha256: str, data: bytes, start: int, end: int, omit=()) -> str:
    """Enacted words excluding disjoint labels and furniture spans in text order."""
    spans = []
    for a, b in omit:
        if not start <= a < b <= end:
            raise ValueError('invalid omitted span')
        spans.append((text_sha256, start, a))
        start = b
    spans.append((text_sha256, start, end))
    return _k.pexpr_key(_k.enacted_text({text_sha256: data}, spans))


def occurrence(node: str, address: str, pexpr: str, label=None) -> dict:
    """The resolver's input row; the provision key is minted only by the resolver in the build store."""
    return _r.occurrence(node, address, pexpr, label or None)
