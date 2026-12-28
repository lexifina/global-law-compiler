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

import os
import sys

IDS_PIN = "9499c8f977519c4ae0bcb4434e87d58f23015093"   # main; compiler/ids tracked from main
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from compiler.ids import CONTRACT_VERSION          # noqa: E402  (tracked from main at IDS_PIN)
from compiler.ids import keys as _k                # noqa: E402
from compiler.frontends.common import contract_keys as _ck, spec_digests as _sd   # noqa: E402

REF_SPEC = CONTRACT_VERSION + "@" + IDS_PIN        # manifest key_spec (not the reference profile)
FMT = "publisher_structured"
UNDATED = "undated"
CORE = True


def build_spec_digests(adapter_impl: str, parser: str, label_spec: str) -> dict:
    """The four digests of table 30. schema: the core schema text files of this commit;
    adapter: the family's code digest (adapter.IMPL); rules: the parser name with its profile;
    labels: the family's label grammar."""
    return _sd.build_spec_digests(_ROOT, adapter_impl, parser=parser, label_spec=label_spec)


def recipe(parser: str) -> str:
    """name@version as the contract writes a recipe: the adapter's parser name "publisher-<profile>-<version>"
    -> "publisher-<profile>@<version>"."""
    if "@" in parser:
        return parser
    name, _, ver = parser.rpartition("-")
    if not name or not ver:
        raise ValueError("parser name without a version: " + parser)
    return name + "@" + ver


_F = _ck.Family(FMT, recipe=recipe)
node_key, content_key, subtree_key, check_runtime = _F.node_key, _F.content_key, _F.subtree_key, _F.check_runtime


def expression(e) -> str:
    return e if isinstance(e, str) and e.strip() else UNDATED


def rendition_id(expr: str, text_sha256: str, parser: str, work: str = None) -> str:
    """FLAG-10223: the provisional expression name is scoped by its work, so the same path and the same words
    in two holdings (two works) are two renditions. Gap (marked): a registry-minted expression key, which is
    work-scoped by construction, replaces this once the expression registry runs."""
    e = expression(expr)
    return _F.rendition_id(e if work is None else work + "@" + e, text_sha256, parser)


def tree_id(work: str, expr: str, rendition: str, digests: dict) -> str:
    return _F.tree_id(work, expression(expr), rendition, digests)


def acquisition_id(source_sha256: str, holding: str, path: str, revision: str | None,
                   manifest_sha256: str | None) -> str:
    """A corpus commit when the holding has one; else the release (the manifest file's hash)."""
    if revision:
        return _k.acquisition_key(source_sha256, holding, path, "commit", revision)
    return _k.acquisition_key(source_sha256, holding, path, "release", manifest_sha256 or "unreleased")
