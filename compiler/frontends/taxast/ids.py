"""Keys for imported tax trees, from the identity core's contract (compiler.ids, identity/1).

The identity core is on main (compiler/ids, tracked; merged from glc-core-id at 95b771bc).
IDS_PIN names that commit: compiler/ids on this branch equals it byte for byte, and keys.py and
canon.py are unchanged from the earlier pin 6675c9d3, so the keys do not change.

Mapping onto the contract:
  rendition  keys.rendition_key(expression, fmt, [(text_sha256, "glc-taxast-import@1")]);
             fmt "publisher_structured" for an XML or HTML source, "plain_text" otherwise;
             text_sha256 is the aligned text, else the source bytes, else the upstream file.
  tree       keys.tree_key(work, expression, rendition, {schema, adapter, rules, labels})
  node       keys.node_key(tree, path): the root's path is (), below it the ord of every step
  content    keys.content_key(own words)
  subtree    keys.subtree_key(content, kind, [(child kind, child subtree key)], not_read)
Gap (marked): work and expression are this profile's provisional names
("w:taxast/<upstream file>", "x:tax:taxast:<snapshot>:<upstream file>"), not registry-minted
keys; the registry is not on main.
"""
import functools
import hashlib
import os
import sys
import unicodedata

IDS_PIN = "95b771bc3530872d0296dc910f676420b9f1a1b2"
_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(_HERE)))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
from compiler.ids import CONTRACT_VERSION          # noqa: E402  (tracked on main, at IDS_PIN)
from compiler.ids import keys as _k                # noqa: E402

HASH_ENCODING = CONTRACT_VERSION + "@" + IDS_PIN   # manifest key_spec
PROFILE = "taxast/1"
IMPORTER_VERSION = "glc-taxast-import/1"
RECIPE = "glc-taxast-import@1"
CODE = ("bundle.py", "importer.py", "exporter.py", "profile.py", "align.py", "spans.py", "ids.py")


def lp(parts):
    """Length-prefixed list (used for run digests only, not for keys)."""
    out = bytearray()
    for p in parts:
        b = p if isinstance(p, bytes) else str(p).encode("utf-8")
        out += str(len(b)).encode() + b":" + b
    return bytes(out)


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def _files(paths):
    h = hashlib.sha256()
    for p in paths:
        h.update(os.path.basename(p).encode() + b"\0" + open(p, "rb").read() + b"\0")
    return h.hexdigest()


@functools.lru_cache(maxsize=1)
def _fixed_digests():
    sdir = os.path.join(_ROOT, "schema", "core")
    schema = _files(sorted(os.path.join(sdir, f) for f in os.listdir(sdir))) if os.path.isdir(sdir) \
        else _sha(b"schema:absent")
    adapter = _files([os.path.join(_HERE, f) for f in CODE])
    labels = _files([os.path.join(_HERE, "profile.py")])
    return schema, adapter, labels


def build_spec(file_sha256):
    """The four digests of table 30. rules: the profile and the upstream file's own hash, so two
    upstream files over one source are two trees."""
    schema, adapter, labels = _fixed_digests()
    return {"schema": schema, "adapter": adapter,
            "rules": _sha((PROFILE + "\0" + file_sha256).encode()), "labels": labels}


def nfc(s):
    return unicodedata.normalize("NFC", s)


def work_id(upstream_file, instrument=None):
    return nfc(instrument or ("w:taxast/" + upstream_file))


def expression_id(snapshot, upstream_file):
    return nfc("x:tax:taxast:%s:%s" % (snapshot, upstream_file))


def rendition_id(expression, text_sha256, markup):
    return _k.rendition_key(expression, "publisher_structured" if markup else "plain_text",
                            [(text_sha256, RECIPE)])


def tree_key(work, expression, rendition, spec):
    return _k.tree_key(work, expression, rendition, {f: spec[f] for f in _k.BUILD_SPEC_FIELDS})


def node_key(tkey, ord_path):
    return _k.node_key(tkey, list(ord_path))


def words_rule(text):
    """Whitespace rule (kept for checks): NFC, runs of white space to one space, trimmed."""
    return " ".join(unicodedata.normalize("NFC", text or "").split())


def content_key(text):
    return _k.content_key(nfc(text or ""))


def subtree_key(ckey, kind, children, unread=False):
    """children: (kind, ord, subtree key) in ord order; the contract hashes (kind, subtree key)."""
    return _k.subtree_key(ckey, kind, [(k, s) for k, _o, s in children], not_read=bool(unread))


def scoped_id(snapshot, upstream_file, upstream_id):
    """The cited form of an upstream id: (snapshot, upstream file, id)."""
    return (snapshot, upstream_file, upstream_id)
