"""The lint engine (lawlint) the front ends import, pinned to one committed revision.

The front ends read the lint engine as a library (its splitter, front matter reader and family layouts).
They used to put the live working tree /data/lint/engine on sys.path, so uncommitted edits there changed
compiler results (17 Dec 2026: 117 of 155 failing compiler tests passed with the engine at its last commit).
The engine is now resolved like this:

  GLC_LINT_ENGINE set   that directory, as given (override: an export, a checkout, or the live tree on purpose)
  otherwise             <cache>/<commit>, a clean export (git archive) of the commit in LINT_ENGINE_PIN,
                        made on first use from the engine repository and reused after that

  cache    GLC_LINT_ENGINE_CACHE, default ~/.cache/glc/lint-engine
  repo     GLC_LINT_ENGINE_REPO, default the repo= line of LINT_ENGINE_PIN (/data/lint/engine): a working tree
           or a bare copy of its .git. Only committed objects are read; its working tree is never used.

By hand:  python3 compiler/frontends/lint_engine.py export   (export the pinned commit; prints the directory)
          python3 compiler/frontends/lint_engine.py path     (the directory the front ends will import)
          python3 compiler/frontends/lint_engine.py check    (the pin, the repository, the export)
To move the pin: put the new commit and its tree in LINT_ENGINE_PIN, export it, run tools/run_tests.sh.
"""
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile

PIN_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "LINT_ENGINE_PIN")
MARK = ".glc-lint-engine"   # written last into a complete export: the commit it holds


# the engine's structure units (lawlint.adapters.core.STRUCT_UNITS)
STRUCT_UNITS = frozenset({"part", "chap", "title", "div", "subdiv", "book", "sect-group"})


def provision_chunks(chunks):
    """The engine's split (lawlint.adapters.core.split_text) without the chunks it keeps for the text under a
    structure heading that no unit follows (path [<structure unit>:<n>]; K5/textdrop fix, 17-18 Dec 2026: before it
    the index dropped that text). The front ends never took that text from the engine: they place it themselves
    (unmarked articles, headings, schedules, explanations), and byte replay checks every byte is in a node. A
    structure chunk would put one provision named after the heading in place of that reading."""
    if not chunks:
        return chunks
    return [c for c in chunks if not (c.get("path") and str(c["path"][-1]).split(":", 1)[0] in STRUCT_UNITS)]


def pin(path=PIN_FILE):
    """{commit, tree, repo, paths} from the pin file (key=value lines, # comments)."""
    out = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.split("#", 1)[0].strip()
            if "=" in line:
                k, v = line.split("=", 1)
                out[k.strip()] = v.strip()
    if len(out.get("commit", "")) != 40:
        raise ValueError("%s: commit= must be a full 40-character commit id" % path)
    out["paths"] = out.get("paths", "lawlint").split()
    return out


def cache_root():
    return os.environ.get("GLC_LINT_ENGINE_CACHE") or os.path.join(
        os.environ.get("XDG_CACHE_HOME") or os.path.join(os.path.expanduser("~"), ".cache"), "glc", "lint-engine")


def _git(repo, *args, **kw):
    return subprocess.run(["git", "-C", repo, "-c", "gc.auto=0", "-c", "maintenance.auto=false", *args],
                          check=True, **kw)


def export(p=None, repo=None, root=None):
    """The directory holding the pinned commit's files; exported (atomically) if it is not there yet."""
    p = p or pin()
    root = root or cache_root()
    final = os.path.join(root, p["commit"])
    if os.path.isfile(os.path.join(final, MARK)):
        return final
    repo = repo or os.environ.get("GLC_LINT_ENGINE_REPO") or p.get("repo", "/data/lint/engine")
    os.makedirs(root, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix=p["commit"][:12] + ".tmp-", dir=root)
    try:
        if p.get("tree"):
            tree = _git(repo, "rev-parse", p["commit"] + "^{tree}", capture_output=True, text=True).stdout.strip()
            if tree != p["tree"]:
                raise RuntimeError("lint engine %s: tree %s, pin says %s" % (p["commit"][:12], tree, p["tree"]))
        proc = subprocess.Popen(["git", "-C", repo, "-c", "gc.auto=0", "archive", "--format=tar", p["commit"], "--",
                                 *p["paths"]], stdout=subprocess.PIPE)
        with tarfile.open(fileobj=proc.stdout, mode="r|") as tf:
            tf.extractall(tmp, filter="data")
        if proc.wait() != 0:
            raise RuntimeError("git archive %s failed in %s" % (p["commit"][:12], repo))
        with open(os.path.join(tmp, MARK), "w", encoding="utf-8") as f:
            f.write(p["commit"] + "\n")
        try:
            os.rename(tmp, final)
        except OSError:   # another process finished the same export first
            if not os.path.isfile(os.path.join(final, MARK)):
                raise
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return final


def engine_dir():
    """GLC_LINT_ENGINE if set, else the export of the pinned commit."""
    env = os.environ.get("GLC_LINT_ENGINE")
    if env:
        return env
    try:
        return export()
    except (OSError, RuntimeError, ValueError, subprocess.CalledProcessError) as exc:
        err = ModuleNotFoundError(
            "lint engine not available: the pinned commit (compiler/frontends/LINT_ENGINE_PIN) could not be "
            "exported (%s). Set GLC_LINT_ENGINE_REPO to a copy of the engine repository, or GLC_LINT_ENGINE "
            "to an engine directory." % exc, name="lawlint")
        raise err from exc


def engine_on_path():
    """Put the engine first on sys.path and return its directory. Refuses a lawlint already imported from
    another directory, so one process never mixes two engines."""
    d = os.path.abspath(engine_dir())
    mod = sys.modules.get("lawlint")
    if mod is not None:
        where = [os.path.realpath(os.path.dirname(x)) for x in (getattr(mod, "__path__", None) or [])]
        if os.path.realpath(d) not in where:
            raise ImportError("lawlint is already imported from %s, not the lint engine %s "
                              "(compiler/frontends/lint_engine.py)" % (", ".join(where) or "?", d), name="lawlint")
    if not sys.path or sys.path[0] != d:
        if d in sys.path:
            sys.path.remove(d)
        sys.path.insert(0, d)
    return d


def _main(argv):
    cmd = argv[1] if len(argv) > 1 else "path"
    if cmd == "export":
        print(export())
    elif cmd == "path":
        print(engine_dir())
    elif cmd == "check":
        p = pin()
        repo = os.environ.get("GLC_LINT_ENGINE_REPO") or p.get("repo", "/data/lint/engine")
        print("pin      %s (tree %s)" % (p["commit"], p.get("tree", "-")))
        print("override GLC_LINT_ENGINE=%s" % (os.environ.get("GLC_LINT_ENGINE") or "-"))
        print("repo     %s" % repo)
        print("export   %s" % export(p, repo))
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(_main(sys.argv))
