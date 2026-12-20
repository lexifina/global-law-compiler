import hashlib
import json

import pytest

from compiler.frontends.taxast.importer import sha1_rule

SOURCE = "Act on tax\r\n\u00a7 1 Scope\r\n(1) Income is taxed.\r\n(2) Re\u0301sumé items.\r\n\u00a7 2 Rate\r\nThe rate is 20 %.\r\n"


def node(i, kind, parent, num, title, text, span, **extra):
    n = {"id": i, "kind": kind, "parent": parent, "num": num, "title": title, "text": text,
         "text_sha1": sha1_rule(text), "span": span, "repealed": False, "in_force_from": None,
         "amended_by": [], "refs": []}
    n.update(extra)
    return n


def find(src, s):
    a = src.index(s.encode("utf-8"))
    return {"start": a, "end": a + len(s.encode("utf-8"))}


def make(nodes_fn=None, source=SOURCE):
    src = source.encode("utf-8")
    nodes = [
        node("XX/T/\u00a71", "section", None, "1", "Scope", "\u00a7 1 Scope", find(src, "\u00a7 1 Scope")),
        node("XX/T/\u00a71/1", "subsection", "XX/T/\u00a71", "1", None, "(1) Income is taxed.",
             find(src, "(1) Income is taxed."), refs=[{"raw": "Income", "to": "XX/T/\u00a72",
                                                        "resolved": True, "act": None, "external": False, "at": 4}]),
        node("XX/T/\u00a71/1~2", "subsection", "XX/T/\u00a71", None, None, "(2) R\u00e9sum\u00e9 items.",
             find(src, "(2) Re\u0301sumé items."), label="x"),
        node("XX/T/\u00a72", "section", None, "2", "Rate", "The rate is 20 %.", find(src, "The rate is 20 %."),
             status="in_force"),
        node("XX/T/\u00a72/t", "table", "XX/T/\u00a72", None, None, "a | b", None,
             cols=["a", "b"], rows=[["1", "2"]], num_rows=[[1, 2]]),
    ]
    if nodes_fn:
        nodes = nodes_fn(nodes)
    doc = {"format": "taxast/1", "cc": "XX", "act": "T", "title": "Test act", "lang": "en",
           "source": {"file": "xx/t.txt", "sha256": hashlib.sha256(src).hexdigest(), "bytes": len(src),
                      "parser": "p_test", "url": None},
           "versions": [], "nodes": nodes, "stats": {"sections": 2}, "act_file": "t"}
    raw = json.dumps(doc, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return raw, src


@pytest.fixture
def tree():
    return make()
