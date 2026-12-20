"""Keys of the identity core (compiler.ids, contract identity/1) for the P6 court trees.

The core is not merged yet. Until it is, its package is loaded from a checkout of the
pinned core commit: P6_IDS_DIR (a folder holding compiler/ids/), else this repository's own
compiler/ids once it exists. Nothing of the core is copied into this branch.
Paths: the root is [], its children [ord], their children [ord, ord] (no root ord)."""
import hashlib, importlib.util, json, os, sys

CORE_COMMIT = "97e42aad3cd9de74dd704ed90738f0651e7b2425"
KEY_SPEC = "identity/1@" + CORE_COMMIT[:7]
_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(_HERE)))
DEFAULT_DIR = "/data/lint/ast-scratch/glc-p6-courts/core-ids-97e42aa"


def _ids_dir():
    d = os.environ.get("P6_IDS_DIR")
    if d:
        return d
    if os.path.isfile(os.path.join(ROOT, "compiler", "ids", "keys.py")):
        return ROOT
    return DEFAULT_DIR


IDS_DIR = _ids_dir()
_pkg = os.path.join(IDS_DIR, "compiler", "ids")
if IDS_DIR == ROOT:
    # The core is merged (main): use it under its contract name, one module object, so the
    # verifier's checks (which import compiler.ids) and this frontend share the same functions.
    if ROOT not in sys.path:
        sys.path.insert(0, ROOT)
    import compiler.ids as _mod  # noqa: E402
    import compiler.ids.keys as K  # noqa: E402
else:
    _spec = importlib.util.spec_from_file_location("p6_core_ids", os.path.join(_pkg, "__init__.py"),
                                                   submodule_search_locations=[_pkg])
    _mod = importlib.util.module_from_spec(_spec)
    sys.modules["p6_core_ids"] = _mod
    _spec.loader.exec_module(_mod)
    import p6_core_ids.keys as K  # noqa: E402
    # Before the merge, the contract name (compiler.ids) points at the pinned checkout loaded
    # above; nothing is copied.
    sys.modules.setdefault("compiler.ids", _mod)
    sys.modules.setdefault("compiler.ids.keys", K)

CONTRACT = getattr(_mod, "CONTRACT_VERSION", "")


def _fsha(p):
    with open(p, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


CORE_FILES = {f: _fsha(os.path.join(_pkg, f)) for f in ("__init__.py", "canon.py", "keys.py")}


def _digest_files(paths):
    h = hashlib.sha256()
    for p in paths:
        with open(p, "rb") as fh:
            b = fh.read()
        name = os.path.relpath(p, ROOT).encode()
        h.update(len(name).to_bytes(8, "big") + name + len(b).to_bytes(8, "big") + b)
    return h.hexdigest()


def _schema_digest():
    d = os.path.join(ROOT, "schema", "core")
    fs = sorted(os.path.join(d, f) for f in os.listdir(d) if f.endswith(".txt")) if os.path.isdir(d) else []
    return _digest_files(fs)


def build_spec(adapter_files, rules_files, labels):
    """The four digests of table 30: schema (schema/core/*.txt bytes), adapter and rules (file
    bytes, path-prefixed), labels (canonical JSON of the sorted label set)."""
    lab = json.dumps(sorted(set(labels)), ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return {"schema": _schema_digest(), "adapter": _digest_files(adapter_files),
            "rules": _digest_files(rules_files), "labels": hashlib.sha256(lab).hexdigest()}


def rendition_id(expression, fmt, text_sha256, recipe):
    return K.rendition_key(expression, fmt, [(text_sha256, recipe)])


def tree_id(work, expression, rendition, spec):
    return K.tree_key(work, expression, rendition, dict(spec))


def node_key(tree, path):
    return K.node_key(tree, list(path))


def content_key(own_words):
    return K.content_key(own_words)


def subtree_key(content, kind, children, not_read):
    """children: [(kind, subtree key)] in ord order."""
    return K.subtree_key(content, kind, [tuple(c) for c in children], bool(not_read))


def manifest():
    return {"key_spec": KEY_SPEC, "core_commit": CORE_COMMIT, "contract": CONTRACT,
            "core_files_sha256": CORE_FILES}
