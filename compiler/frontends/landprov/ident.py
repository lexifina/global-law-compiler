"""The identity contract this adapter is pinned to: compiler.ids (identity/1) at the identity core's commit
95b771bc, as merged into main (keys/1, KEYS_PIN.md).

compiler/ids is checked on import against the git blob ids of every file of the core at that commit, so a
build never runs on another version of the contract by accident. Moving the pin is a deliberate change:
PIN and BLOBS together, taken from `git ls-tree <commit> compiler/ids/`, followed by a new sample build."""
from __future__ import annotations

import hashlib
import os

PIN = "95b771bc3530872d0296dc910f676420b9f1a1b2"
BLOBS = {"__init__.py": "8d44d71bcc4ff63da08939d4c936e829ced2a60c",
         "canon.py": "b6a8b92347389b94bc0b5bbc704e15fadd3614d6",
         "context.py": "c0c16067888f58d51e763f009a01c4fce60f6006",
         "crosswalk.py": "059a49c23ed5f47a2b885ba81be3b2b34616307b",
         "keys.py": "ef9cb7901e3897856638d007d5e499e332e7092f",
         "lineage.py": "a5e4e5926d284fac78c1d4c8c4f13df18de8dddf",
         "manifest.py": "ba6ebcbf347ae989e6ff83435a3e8ec6f2f87f71",
         "registry.py": "4dc2ecf9f9f14a9e5aaf5496ce2e10c52f63a257",
         "resolver.py": "e80ed977424737c6df9d1c664d59368512e80596",
         "spans.py": "a938e6881b0e034a069763fae4318efa9da60448",
         "tombstone.py": "8279860d16c45bb22174020465747e5544d70336"}

from compiler.ids import CONTRACT_VERSION, keys   # noqa: E402
from compiler.ids.canon import check_runtime     # noqa: E402

KEY_SPEC = "%s@%s" % (CONTRACT_VERSION, PIN)


def _blob(path):
    data = open(path, "rb").read()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def check():
    here = os.path.dirname(os.path.abspath(keys.__file__))
    bad = {f: _blob(os.path.join(here, f)) for f, want in BLOBS.items()
           if _blob(os.path.join(here, f)) != want}
    if bad:
        raise RuntimeError("compiler.ids is not the pinned identity core %s: %s" % (PIN[:12], sorted(bad)))
    check_runtime()


check()
