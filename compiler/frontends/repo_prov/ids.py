"""Keys of this family from the identity core's contract (compiler.ids, identity/1, pinned commit
IDS_PIN: main c60e59f, where glc-core-id 95b771b is merged; keys.py and canon.py are identical to
glc-core-id 97e42aa, the earlier pin). compiler/ids is tracked from main.

  rendition  keys.rendition_key(expression, fmt, [(text_sha256, "repo_prov@<version>"), ...]):
             fmt "marked_text" for Markdown files, "plain_text" otherwise; one component per
             distinct text of the act, in file order
  tree       keys.tree_key(work, expression, rendition, {schema, adapter, rules, labels})
  node       keys.node_key(tree, path): the root's path is [], below it the ord of every step
             below the root (the root row keeps ord 1; its ord is not part of any path)
  content    keys.content_key(own words)
  subtree    keys.subtree_key(content, kind, [(child kind, child subtree key)], not_read)
Gap (marked): work and expression are this family's provisional names ("w:<unit>/<act>",
"current"), not registry-minted keys; the registry is not on main."""
from __future__ import annotations

import functools
import hashlib
import os

try:
    from compiler.ids import CONTRACT_VERSION
    from compiler.ids import keys as K
except ImportError as _x:                            # pragma: no cover - setup error, not a data path
    raise ImportError("identity core missing: run compiler/frontends/repo_prov/fetch_ids.sh") from _x

IDS_PIN = "c60e59fd418ea62772caaee6437e8d972193f0ea"
REF_SPEC = CONTRACT_VERSION + "@" + IDS_PIN[:7]     # manifest key_spec (not the reference profile)
CORE = True
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _files(paths) -> str:
    h = hashlib.sha256()
    for p in paths:
        with open(p, "rb") as f:
            h.update(os.path.basename(p).encode() + b"\0" + f.read() + b"\0")
    return h.hexdigest()


@functools.lru_cache(maxsize=4)
def build_spec(adapter_impl: str, parser: str, rules_files: tuple, label_spec: str) -> tuple:
    """The four digests of table 30, as sorted (field, digest) pairs. schema: the core schema
    text files of this commit; adapter: the family's code digest; rules: the parser name and
    the lint splitter files it reads; labels: the family's label rules (annex words, repealed
    markers, blind headings)."""
    sdir = os.path.join(_ROOT, "schema", "core")
    sch = _files(sorted(os.path.join(sdir, f) for f in os.listdir(sdir))) if os.path.isdir(sdir) \
        else _sha(b"schema:absent")
    return tuple(sorted(dict(schema=sch, adapter=adapter_impl,
                             rules=_sha(parser.encode() + b"\0" + _files(rules_files).encode()),
                             labels=_sha(label_spec.encode("utf-8"))).items()))


def recipe(parser: str) -> str:
    """name@version: "repo_prov/0.1.0" -> "repo_prov@0.1.0"."""
    return parser if "@" in parser else parser.replace("/", "@", 1)


def fmt_of(path: str) -> str:
    return "marked_text" if path.lower().endswith((".md", ".markdown")) else "plain_text"


def rendition_id(expression: str, fmt: str, components) -> str:
    return K.rendition_key(expression, fmt, list(components))


def tree_id(work: str, expression: str, rendition: str, digests: dict) -> str:
    return K.tree_key(work, expression, rendition, {f: digests[f] for f in K.BUILD_SPEC_FIELDS})


def node_key(tree: str, path) -> str:
    """path: [] for the root, then the ord of every step below it."""
    return K.node_key(tree, list(path))


def content_key(own_words: str) -> str:
    return K.content_key(own_words)


def subtree_key(ckey: str, unread: bool, children, kind: str) -> str:
    """children: (kind, ord, subtree key) in ord order; the contract hashes (kind, subtree key)."""
    return K.subtree_key(ckey, kind, [(k, s) for k, _o, s in children], not_read=bool(unread))
