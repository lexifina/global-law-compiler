"""Estonian adapter: one tree per provision file of the held repository at the PIN.

Each provision file (seadused/<act>/para-*.md, preambul.md, ps/...) is one source
(bytes identified by sha256) with one acquisition per repository path. The text is
the NFC form of the bytes (method as_received; the held files are UTF-8 without CR).

For provenance join tree.acquisition to acquisition.acquisition_id. The shared
text.acquisition identifies the extraction, not each occurrence.

Tree shape (decision: one tree per provision file):
  instrument (root, whole text)
    provision (whole text without the trailing newline; label from the heading)
      heading (line 1)
A provision whose body is only the heading (for example "# .") has the heading child
only. state_printed comes from versions.text_state over the lines after the heading.
Keys use the reference functions (profile glc-s1-ref-v1) until compiler/ids lands.
"""
from __future__ import annotations

import hashlib
import os
import unicodedata

from . import labels as L
from . import versions as V

PARSER = "ee_git-1"
HOLDING = "ast-inputs/estonia-law.git"
MEDIA = "text/markdown"


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _impl() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    h = hashlib.sha256()
    for f in ("adapter.py", "labels.py", "versions.py"):
        with open(os.path.join(here, f), "rb") as fh:
            h.update(f.encode() + b"\0" + fh.read())
    return h.hexdigest()


IMPL = _impl()
STATE = {"repealed": "repealed_marker", "omitted_by_publisher": "omitted_by_publisher",
         "struck_out": "omitted_by_publisher", "placeholder": "reserved", "empty": "reserved",
         "mixed_marker": "text", "text": "text"}


def as_text(data: bytes) -> bytes:
    s = data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
    return unicodedata.normalize("NFC", s).encode("utf-8")


def emit(out: dict, path: str, data: bytes, keys, run: str, expression: str,
         commit: str = V.PIN, observed_on: str = V.OBSERVED_ON, parser: str = PARSER) -> tuple[str, dict]:
    """Append the rows of one provision file to out (table -> rows; out["_blobs"]).

    parser names the parser revision recorded in text.extractor and build_spec.digests.parser.
    It enters the occurrence keys (tree_id, node_key) only: content, subtree and provision keys
    are computed from the words and the address and do not depend on it."""
    add = lambda t, r: out.setdefault(t, []).append(r)
    blobs = out.setdefault("_blobs", {})
    seen = out.setdefault("_seen", {"source": set(), "text": set()})
    h = sha(data)
    if h not in seen["source"]:
        seen["source"].add(h)
        blobs[h] = data
        add("source", dict(source_sha256=h, bytes=len(data)))
    aid = "acq:" + sha((h + "|" + path).encode())[:16]
    add("acquisition", dict(acquisition_id=aid, source_sha256=h, media_type=MEDIA, holding=HOLDING,
                            path=path, robots_state="bulk_release", licence=V.LICENCE,
                            authority="third_party", retrieved_from=V.ORIGIN, commit=commit,
                            observed_on=observed_on))
    A = as_text(data)
    th = sha(A)
    if th not in seen["text"]:
        seen["text"].add(th)
        blobs[th] = A
        add("text", dict(text_sha256=th, acquisition=aid, source_sha256=h, extractor=parser,
                         offset_unit="utf8-bytes", method="as_received"))
    act = V.act_of(path)
    work = V.act_address(act)
    # One rendition per provision file: identical texts in two files of one act (for example two
    # repealed paragraphs) are two renditions, so each rendition has exactly one tree.
    rend = "r:" + sha((work + "|" + expression + "|" + th + "|" + path).encode())[:24]
    add("rendition", dict(rendition_id=rend, work=work, expression=expression, text=th))
    digests = {"text": th, "parser": parser, "implementation": IMPL, "file": path}
    tid = keys.tree_id(work, expression, rend, digests)
    tree = dict(tree_id=tid, acquisition=aid, rendition=rend, root_key=None, origin="built", first_run=run,
                build_spec={"expression": expression, "digests": digests})
    add("tree", tree)
    s = A.decode("utf-8")
    nl = A.find(b"\n")
    h_end = len(A) if nl < 0 else nl
    p_end = len(A.rstrip(b"\n"))
    first, rest = s.split("\n", 1) if "\n" in s else (s, "")
    st = V.text_state(rest)
    name = path.rsplit("/", 1)[-1]
    hd = L.parse_heading(first)
    lab = hd["label"]
    k1 = keys.node_key(tid, [1])
    k2 = keys.node_key(tid, [1, 1])
    k3 = keys.node_key(tid, [1, 1, 1])
    root = dict(tree_id=tid, node_key=k1, parent_key=None, ord=1, ord_source="file_order",
                kind="instrument", segments=[[th, 0, len(A), None]], basis="file_layout",
                state_printed="text", quality="ok", ext={"act": act, "file": path})
    # The provision owns the words after its heading line: one role-marked piece ("closing",
    # after its only child, the heading). Without words after the heading it has one plain segment.
    pseg = [[th, h_end, p_end, "closing"]] if p_end > h_end else [[th, 0, p_end, None]]
    prov = dict(tree_id=tid, node_key=k2, parent_key=k1, ord=1, ord_source="file_order",
                kind="provision", segments=pseg, basis="file_layout",
                state_printed=STATE[st], quality="ok")
    if hd["form"] != "unknown" and lab and lab.encode("utf-8") in A[:h_end]:
        prov["label_raw"], prov["label_source"] = lab, "text"
    else:
        prov["label_source"] = "counted"
    key, how = L.label(first, name, use_path=False)
    pk_part = key if key is not None else "file:" + name
    base = sha((work + "|" + pk_part).encode())[:20]
    pext = {"label_key": key, "label_from": how}
    if hd["form"] == "preamble":
        pext["preamble"] = True
    if st == "mixed_marker":
        pext["quarantine"] = "mixed_marker"
    if st != "text":
        pext["text_state"] = st
    prov["ext"] = pext
    # A repeated address needs resolver evidence. Withhold the provisional
    # key from the entire group, including the first row already emitted.
    first_prov = seen.setdefault("pk", {}).setdefault((expression, base), prov)
    if first_prov is prov:
        prov["provision_key"] = "p:ee-" + base
    else:
        first_prov.pop("provision_key", None)
        for row in (first_prov, prov):
            row["ext"]["identity_pending"] = "address_collision"
    head = dict(tree_id=tid, node_key=k3, parent_key=k2, ord=1, ord_source="file_order",
                kind="heading", segments=[[th, 0, h_end, None]], basis="rule",
                state_printed="text", quality="ok")
    tree["root_key"] = k1
    out.setdefault("node", []).extend([root, prov, head])
    return tid, {"path": path, "act": act, "state": st, "label_key": key, "label_from": how}
