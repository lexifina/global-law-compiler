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

import os
import sys

IDS_PIN = "c60e59fd418ea62772caaee6437e8d972193f0ea"   # main, identity core merged
IDS_PREVIOUS_PIN = "9499c8f977519c4ae0bcb4434e87d58f23015093"
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from compiler.ids import CONTRACT_VERSION          # noqa: E402  (tracked, from main at IDS_PIN)
from compiler.ids import keys as _k                # noqa: E402
from compiler.frontends.common import contract_keys as _ck, spec_digests as _sd   # noqa: E402

REF_SPEC = CONTRACT_VERSION + "@" + IDS_PIN
FMT = "print_text_layer"
CORE = True
BUILD_SPEC_FIELDS = _k.BUILD_SPEC_FIELDS


_F = _ck.Family(FMT, recipe=_ck.recipe_dash)
recipe, rendition_id, tree_id, node_key = _F.recipe, _F.rendition_id, _F.tree_id, _F.node_key
content_key, subtree_key, check_runtime = _F.content_key, _F.subtree_key, _F.check_runtime


def schema_digest() -> str:
    return _sd.schema_digest(_ROOT)


def build_spec_digests(adapter_impl: str, parser: str, extractor: str, grammar: str) -> dict:
    """The four digests of table 30. schema: core schema text files of this commit; adapter: the
    family code digest; rules: parser name and text extractor recipe; labels: the label grammar."""
    return _sd.build_spec_digests(_ROOT, adapter_impl, parser=parser, rules_text=extractor, label_spec=grammar)


def enacted_text(texts: dict, spans) -> str:
    """Contract enacted text of a provision from its ordered spans [(text_sha256, start, end)]."""
    return _k.enacted_text(texts, spans)


def pexpr_key(enacted: str) -> str:
    """Contract expression key (e:) of a provision's enacted words."""
    return _k.pexpr_key(enacted)


def acquisition_id(source_sha256: str, holding: str, path: str, retrieved_at: str) -> str:
    """Table 31 key from the core: (bytes, holding, path, retrieval time). Every acquisition of this
    family carries a UTC retrieval time (stated, or the held copy mtime with ext.retrieval_basis)."""
    return _k.acquisition_key(source_sha256, holding, path, "retrieved_at", retrieved_at)
