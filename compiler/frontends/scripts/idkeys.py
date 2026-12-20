"""Keys of this family from the identity core (compiler.ids, identity/1, keys/1).

The adapter imports the embedded compiler/ids. GLC_IDS only supplies a fallback search path.

  rendition  keys.rendition_key(expression, "marked_text", [(text_sha256, "scripts_b1@1:" + file digest)])
  tree       keys.tree_key(work, expression, rendition, {schema, adapter, rules, labels})
  node       keys.node_key(tree, path): root [], below it the ord of every step
  content    keys.content_key(own words)
  subtree    keys.subtree_key(content, kind, [(child kind, child subtree key)], not_read)
  provision  never made here: the parser hands over a candidate (work, label path, digest);
             the resolver of the build store mints the key.
Gap (marked): work and expression are this family's provisional names ("w:<unit>/<act>",
"current"), not registry-minted keys; the registry is applied by the binding step (ids_bind).
"""
from __future__ import annotations

import importlib
import os

# Embedded compiler/ids; compare tree ids in tests/scripts/test_embedded.py.
IDS_PIN = "3cc461450a9f9aa1f05f74bb4c2c2304caea2fed"
KEY_VERSION = "keys/1"
# default: the repository's own compiler/ids; GLC_IDS points at another checkout
DEFAULT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
ROOT_DIR = os.environ.get("GLC_IDS", DEFAULT)


def load(root=None):
    """Make compiler.ids importable from the checkout at root and return the package."""
    import compiler
    extra = os.path.join(root or ROOT_DIR, "compiler")
    if extra not in list(compiler.__path__):
        compiler.__path__.append(extra)
    ids = importlib.import_module("compiler.ids")
    for m in ("keys", "canon", "registry", "resolver", "crosswalk", "lineage", "tombstone"):
        importlib.import_module("compiler.ids." + m)
    return ids


try:
    ids = load()
    K = ids.keys
    KEY_SPEC = ids.CONTRACT_VERSION + "@" + IDS_PIN
    AVAILABLE = True
except ImportError:          # tests skip when the pinned core is not checked out
    ids = K = None
    KEY_SPEC = "identity/1@" + IDS_PIN
    AVAILABLE = False
