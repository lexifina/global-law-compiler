"""Keys of the multilingual family (BE, CH) from the identity core contract (compiler.ids,
identity/1) at the pin IDS_PIN.

The identity core is on main (9499c8f97751; compiler/ids tree cc954a52896f is byte-equal
to glc-core-id IDS_PIN). It is imported from this clone; GLC_IDS may name another folder
holding compiler/ids (searched after this clone).

Mapping onto the contract:
  rendition  rendition_key(expression, "marked_text", [(text_sha256, "multilang@<version>")])
  tree       tree_key(work, expression, rendition, {schema, adapter, rules, labels})
  node       node_key(tree, path): the root is the empty path; below it the ord of every
             step (the root ord 1 of the adapter path is dropped)
  content    content_key(own words)
  subtree    subtree_key(content, kind, [(child kind, child subtree key)], not_read)
Gap (marked): work and expression are this family's provisional names, not registry-minted
keys; the registry is not on main.
"""
from __future__ import annotations

import functools
import hashlib
import importlib
import os
import sys

IDS_PIN = "97e42aad3cd9de74dd704ed90738f0651e7b2425"
_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(_HERE)))


def _load():
    if _ROOT not in sys.path:
        sys.path.insert(0, _ROOT)
    import compiler
    extra = os.environ.get("GLC_IDS")
    if extra:
        p = os.path.join(extra, "compiler")
        if p not in list(compiler.__path__):
            compiler.__path__.append(p)
    ids = importlib.import_module("compiler.ids")
    return ids, importlib.import_module("compiler.ids.keys")


_ids, _k = _load()
CONTRACT_VERSION = _ids.CONTRACT_VERSION
REF_SPEC = CONTRACT_VERSION + "@" + IDS_PIN          # manifest key_spec (not the reference profile)
FMT = "marked_text"
CORE = True
RULES = ("corpus.py", "lang.py", "twins.py", "be_art.py")
LABELS = ("labels.py", "ch_labels.py", "be_art.py")


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _files(paths) -> str:
    h = hashlib.sha256()
    for p in paths:
        with open(p, "rb") as fh:
            h.update(os.path.basename(p).encode() + b"\0" + fh.read() + b"\0")
    return h.hexdigest()


@functools.lru_cache(maxsize=8)
def build_spec_digests(adapter_impl: str) -> dict:
    """The four digests of table 30. schema: the core schema text files of this commit;
    adapter: the family code digest (adapter._impl); rules: segmentation, language and twin
    rules; labels: the label rules (BE article names, CH margin labels)."""
    sdir = os.path.join(_ROOT, "schema", "core")
    sch = _files(sorted(os.path.join(sdir, f) for f in os.listdir(sdir))) if os.path.isdir(sdir) \
        else _sha(b"schema:absent")
    return dict(schema=sch, adapter=adapter_impl,
                rules=_files([os.path.join(_HERE, f) for f in RULES]),
                labels=_files([os.path.join(_HERE, f) for f in LABELS]))


def recipe(parser: str) -> str:
    """name@version as the contract writes a recipe: "multilang-1" -> "multilang@1"."""
    if "@" in parser:
        return parser
    name, _, ver = parser.rpartition("-")
    return name + "@" + ver if name and ver else parser + "@0"


def rendition_id(expression: str, text_sha256: str, parser: str) -> str:
    return _k.rendition_key(expression, FMT, [(text_sha256, recipe(parser))])


def tree_id(work: str, expression: str, rendition: str, digests: dict) -> str:
    return _k.tree_key(work, expression, rendition, {f: digests[f] for f in _k.BUILD_SPEC_FIELDS})


def node_key(tree: str, path) -> str:
    """path as the adapter builds it: [1] for the root, [1, ord, ...] below."""
    p = list(path)
    if not p or p[0] != 1:
        raise ValueError("adapter paths start at the root ord 1")
    return _k.node_key(tree, p[1:])


def content_key(own_words: str) -> str:
    return _k.content_key(own_words)


def subtree_key(ckey: str, unread: bool, children, kind: str) -> str:
    """children: (kind, ord, subtree key) in ord order; the contract hashes (kind, subtree key)."""
    return _k.subtree_key(ckey, kind, [(k, s) for k, _o, s in children], not_read=bool(unread))
