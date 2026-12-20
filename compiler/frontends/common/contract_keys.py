"""Contract keys for a family adapter, one copy for every family (identity/1, compiler.ids.keys).

Seven families on main (pl_prov, multilang, publisher, gazette, landact, pdffam, repoact) wrote the
same five wrappers in their idkeys.py; this module reproduces them byte for byte, so that a family
can replace its copy with:

    from compiler.frontends.common.contract_keys import Family, recipe_slash
    K = Family("marked_text", recipe=recipe_slash)            # or recipe_dash, or the family's own
    K.rendition_id(expression, text_sha256, parser)
    K.tree_id(work, expression, rendition, digests)            # digests: at least the four of table 30
    K.node_key(tree, path)                                     # adapter path: [1] root, [1, ord, ...]
    K.content_key(own_words)
    K.subtree_key(ckey, unread, children, kind)                # children: (kind, ord, subtree key)

Families whose paths already start below the root (repo_prov, p6courts) pass root_ord=False.
Spec digests (table 30) are in common/spec_digests.py; this module does not compute them.
"""
from __future__ import annotations

import os
import sys

_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from compiler.ids import canon as _c, keys as _k   # noqa: E402


def recipe_slash(parser: str) -> str:
    """"gazette/0.1.0" -> "gazette@0.1.0" (gazette, landact, repoact, repo_prov)."""
    return parser if "@" in parser else parser.replace("/", "@", 1)


def recipe_dash(parser: str) -> str:
    """"pdffam-0.1.0" -> "pdffam@0.1.0" (pdffam). No dash: returned unchanged."""
    if "@" in parser:
        return parser
    name, _, ver = parser.rpartition("-")
    return name + "@" + ver


class Family:
    def __init__(self, fmt: str, recipe=recipe_slash, root_ord: bool = True):
        self.fmt, self.recipe, self.root_ord = fmt, recipe, root_ord

    def rendition_id(self, expression: str, text_sha256: str, parser: str) -> str:
        return _k.rendition_key(expression, self.fmt, [(text_sha256, self.recipe(parser))])

    def tree_id(self, work: str, expression: str, rendition: str, digests: dict) -> str:
        return _k.tree_key(work, expression, rendition, {f: digests[f] for f in _k.BUILD_SPEC_FIELDS})

    def node_key(self, tree: str, path) -> str:
        p = list(path)
        if self.root_ord:
            if not p or p[0] != 1:
                raise ValueError("adapter paths start at the root ord 1")
            p = p[1:]
        return _k.node_key(tree, p)

    @staticmethod
    def content_key(own_words: str) -> str:
        return _k.content_key(own_words)

    @staticmethod
    def subtree_key(ckey: str, unread: bool, children, kind: str) -> str:
        return _k.subtree_key(ckey, kind, [(k, s) for k, _o, s in children], not_read=bool(unread))

    @staticmethod
    def check_runtime() -> None:
        _c.check_runtime()
