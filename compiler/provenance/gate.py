"""Provenance gates (pf-gate/1): nothing formal is admitted, scored or counted without a glc-prov/1
record that resolves (SPEC.md v1, section 8).

A record passes only if it is well formed and every place is RESOLVED: one node, one byte span whose
bytes give quote_sha256 and quote_key, the words current, the snapshot registered for that level/unit.
STALE does not pass (the work is re-checked first). A theorem that stands for several places lists
every place; a counted error has exactly one witness place. A file that makes no claim about any
provision carries the method label instead; it can never be admitted as a finding about law.

In-file marks (K2 fixes the syntax, SPEC 8):
  Lean     `-- glc-prov: sha256:<record digest>` above the declaration; the record in <file>.prov.jsonl
  SMT-LIB  `; glc-prov: <canonical JSON record>` in the header, one per check
  Python   `# glc-prov: <canonical JSON record>`
  any      `<comment> glc-prov: method` = no provision claim (method, lemma library, tool)
A sealed file that cannot change keeps its records in <file>.prov.jsonl only (artefact.file names it).

Modes, one per gate, in MODE_FILE (default "report"):
  report   log what would be refused; the old path decides (exit 0)
  enforce  refuse (exit 1)
Every decision is one JSON line in LOG.

New artefacts: whatever a gate's
mode, an artefact that is not in the sealed legacy register (every artefact identity held at the recorded cutoff;
MODE_FILE "new_artefacts": cutoff, register, sha256) is decided as in enforce mode: it passes only if it resolves, or
it is refused with its reasons. Legacy artefacts keep their gate's mode until their own cleanup passes. The rule fails
closed: without a readable MODE_FILE it still holds with the default register, a register that does not hash to its
recorded sha256 makes every artefact new, and an artefact shown without an identity is new. Only "mode": "off" in
MODE_FILE "new_artefacts" switches it off. Identities (an artefact is legacy only when every identity it shows is held):
  lean_decl  "<short name>\\t<statement sha256>"  a Lean theorem read from its file (a new statement is a new
                                                  artefact, a new proof of the same statement is not)
  lean_name  full theorem name / record id      where only the name is known (proved_by, --record)
  file_body  sha256 of a file without its glc-prov lines (SMT-LIB, Python, a Lean file without theorems)
  z3_id      a Z3 record id (<sha256>#<check>)   z3_entry  a producer artefact id (showcase entry)
  error      a counted error's ledger key"""
import datetime
import fcntl
import gzip
import hashlib
import json
import os
import re

from .model import INVALID, RESOLVED, SCHEMA, form_errors, record_digest, record_errors
from .resolver import resolve_record

MODE_FILE = os.environ.get("PROV_GATE_MODE_FILE", "/data/lint/work/provenance-fix/gate-mode.json")
LOG = os.environ.get("PROV_GATE_LOG", "/data/lint/work/provenance-fix/gate-log.jsonl")
LEGACY_DEFAULT = os.environ.get("PROV_GATE_LEGACY", "/data/lint/work/provenance-fix/k17/legacy/register.tsv.gz")
GATES = ("proof-intake", "proof-standard", "error-admit", "compile-trace")
METHOD = "METHOD_ONLY"
NEW_KINDS = ("lean_decl", "lean_name", "file_body", "z3_id", "z3_entry", "error")
RECORD_KIND = {"lean_theorem": "lean_name", "z3_check": "z3_id", "counted_error": "error"}

_MARK = re.compile(r"^\s*(?:--|;+|#|//)\s*glc-prov:\s*(.+?)\s*$")
_DIGEST = re.compile(r"sha256:([0-9a-f]{64})")
_DECL = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*(theorem|lemma)\s+([^\s:({\[]+)", re.M)
_NS = re.compile(r"^[ \t]*(namespace|section|end)\b[ \t]*([^\s]*)", re.M)
_WHERE = re.compile(r"where\b")
_LEGACY = {}


def mode(gate):
    try:
        m = json.load(open(MODE_FILE))
        v = m.get("gates", {}).get(gate, m.get("default", "report"))
    except (OSError, ValueError):
        v = "report"
    return v if v in ("report", "enforce") else "report"


def new_policy():
    """The new-artefact rule {mode, cutoff, register, sha256}; None only when MODE_FILE says new_artefacts.mode = off."""
    try:
        p = json.load(open(MODE_FILE)).get("new_artefacts")
    except (OSError, ValueError, AttributeError):
        p = None
    if isinstance(p, dict) and p.get("mode") == "off":
        return None
    p = dict(p) if isinstance(p, dict) else {}
    p["mode"] = "enforce"
    p.setdefault("register", LEGACY_DEFAULT)
    return p


def legacy_register(policy):
    """-> (set of "kind\\tvalue", None) or (None, why). The register must hash to its recorded sha256 (MODE_FILE, else
    <register>.sha256); anything else fails closed."""
    path = policy.get("register") or LEGACY_DEFAULT
    want = policy.get("sha256")
    if not want:
        try:
            want = open(path + ".sha256").read().split()[0]
        except (OSError, IndexError):
            return None, "the legacy register has no recorded sha256"
    try:
        st = os.stat(path)
    except OSError as e:
        return None, "the legacy register is unreadable (%s)" % type(e).__name__
    k = (path, want, st.st_size, st.st_mtime_ns)
    if k not in _LEGACY:
        b = open(path, "rb").read()
        if hashlib.sha256(b).hexdigest() != want:
            r = (None, "the legacy register %s does not hash to its recorded sha256" % os.path.basename(path))
        else:
            txt = (gzip.decompress(b) if path.endswith(".gz") else b).decode("utf-8")
            r = ({x for x in txt.split("\n") if x.split("\t", 1)[0] in NEW_KINDS}, None)
        _LEGACY.clear()
        _LEGACY[k] = r
    return _LEGACY[k]


def write_register(path, identities):
    """Seal a legacy register: sorted "kind\\tvalue" lines, gzip without a timestamp; <path>.sha256 beside it. -> sha256."""
    lines = sorted({"%s\t%s" % (k, v) for k, v in identities if k in NEW_KINDS and v and "\n" not in v})
    b = gzip.compress(("\n".join(lines) + "\n").encode("utf-8"), mtime=0)
    sha = hashlib.sha256(b).hexdigest()
    with open(path + ".tmp", "wb") as f:
        f.write(b)
    os.replace(path + ".tmp", path)
    with open(path + ".sha256", "w") as f:
        f.write("%s  %s\n" % (sha, os.path.basename(path)))
    return sha


def classify(identities):
    """-> (new, why) for ONE artefact shown by its identities [(kind, value)]: legacy only when every one is held."""
    pol = new_policy()
    if pol is None:
        return False, "new-artefact rule off (MODE_FILE new_artefacts.mode = off)"
    ids = [(k, v) for k, v in (identities or []) if k and v]
    if not ids:
        return True, "no artefact identity: decided as new"
    reg, why = legacy_register(pol)
    if reg is None:
        return True, why + ": decided as new"
    miss = [i for i in ids if "%s\t%s" % i not in reg]
    if miss:
        return True, "new since the cutoff %s (%s %s not in the legacy register)" % (
            pol.get("cutoff", "?"), miss[0][0], miss[0][1].replace("\t", " ")[:90])
    return False, "legacy (held at the cutoff %s)" % pol.get("cutoff", "?")


def _lean_head(seg):
    """The statement of one declaration: from its keyword to the first `:=` (or a `|` / `where` line) outside brackets,
    comments dropped and white space folded. The proof is not part of it."""
    out, depth, i, n = [], 0, 0, len(seg)
    while i < n:
        c = seg[i]
        if seg.startswith("--", i):
            j = seg.find("\n", i)
            i = n if j < 0 else j
            continue
        if seg.startswith("/-", i):
            d, j = 1, i + 2
            while j < n and d:
                if seg.startswith("/-", j):
                    d, j = d + 1, j + 2
                elif seg.startswith("-/", j):
                    d, j = d - 1, j + 2
                else:
                    j += 1
            out.append(" ")
            i = j
            continue
        if c == '"':
            j = i + 1
            while j < n and seg[j] != '"':
                j += 2 if seg[j] == "\\" else 1
            out.append(seg[i:j + 1])
            i = j + 1
            continue
        if c in "([{⟨":
            depth += 1
        elif c in ")]}⟩":
            depth = max(0, depth - 1)
        elif depth == 0:
            if seg.startswith(":=", i):
                break
            if c == "\n":
                rest = seg[i + 1:i + 80].lstrip(" \t")
                if rest.startswith("|") or _WHERE.match(rest):
                    break
        out.append(c)
        i += 1
    return " ".join("".join(out).split())


def lean_declarations(text):
    """Every theorem/lemma of a Lean file: [{name, short, full, stmt}] (stmt = sha256 of its statement, see _lean_head)."""
    t = text.replace("\r\n", "\n")
    ms = list(_DECL.finditer(t))
    ev = [(m.start(), m.group(1), m.group(2)) for m in _NS.finditer(t)]
    out, stack, e = [], [], 0
    for i, m in enumerate(ms):
        while e < len(ev) and ev[e][0] < m.start(1):
            _, kw, nm = ev[e]
            e += 1
            if kw == "namespace":
                stack.append([x for x in nm.split(".") if x])
            elif kw == "section":
                stack.append([])
            elif stack:
                stack.pop()
        lim = ms[i + 1].start(1) if i + 1 < len(ms) else len(t)
        name = m.group(2)
        full = name[7:] if name.startswith("_root_.") else ".".join([x for s in stack for x in s] + [name])
        head = _lean_head(t[m.start(1):lim])
        out.append(dict(name=name, short=name.rsplit(".", 1)[-1], full=full,
                        stmt=hashlib.sha256(("glc-lean-stmt/1\n" + head).encode("utf-8")).hexdigest()))
    return out


def body_sha(text):
    """sha256 of a file's text without its glc-prov lines (adding or fixing a record does not make a new artefact)."""
    return hashlib.sha256("\n".join(x for x in text.replace("\r\n", "\n").split("\n") if not _MARK.match(x)).encode("utf-8")).hexdigest()


def decl_identity(d):
    return ("lean_decl", "%s\t%s" % (d["short"], d["stmt"]))


def file_identities(path, decl=None):
    """[(kind, value)] of an artefact file: one per Lean theorem (only those named `decl` when given), else its body."""
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return []
    if path.endswith(".lean"):
        ds = lean_declarations(text)
        if decl is not None:
            short = decl.rsplit(".", 1)[-1]
            return [decl_identity(d) for d in ds if d["short"] == short]
        if ds:
            return [decl_identity(d) for d in ds]
    return [("file_body", body_sha(text))]


def record_identities(rec):
    a = (rec.get("artefact") or {}) if isinstance(rec, dict) else {}
    k = RECORD_KIND.get(a.get("kind"))
    return [(k, a["id"])] if k and isinstance(a.get("id"), str) and a["id"] else []


def prefetch_records(src, recs):
    """One store read for every provision key of these records (and one index read per unit for their texts), so that
    a file with thousands of theorems is not resolved with one store scan per place."""
    if not hasattr(src, "prefetch"):
        return
    pl = [p for r in recs if isinstance(r, dict) for p in (r.get("places") or []) if isinstance(p, dict)
          and isinstance(p.get("provision_key"), str)]
    src.prefetch(sorted({p["provision_key"] for p in pl}))
    if hasattr(src, "prefetch_texts"):
        src.prefetch_texts(sorted({(p.get("level"), o["unit"], o["prov_id"]) for p in pl
                                   for o in src.occurrences(p["provision_key"])}, key=str))


def check_record(rec, src):
    """-> {ok, status, reasons, resolution}; ok only when the record resolves fully."""
    bad = record_errors(rec)
    if bad and not (isinstance(rec, dict) and isinstance(rec.get("places"), list)):
        return dict(ok=False, status=INVALID, reasons=bad, resolution=None)
    r = resolve_record(rec, src)
    reasons = list(r.get("reasons", []))
    for i, p in enumerate(r.get("places", [])):
        if p["status"] != RESOLVED:
            reasons += ["place %d: %s %s" % (i, p["status"], "; ".join(p.get("reasons", [])[:2]))]
            if p.get("candidates"):
                reasons.append("place %d: %d candidates (list every place explicitly)" % (i, len(p["candidates"])))
    return dict(ok=r["status"] == RESOLVED, status=r["status"], reasons=reasons, resolution=r)


def missing_keys(rec):
    """Store-free check: which required fields a record or its places lack (for cheap pre-screens)."""
    out = set(x for x in record_errors(rec) if not x.startswith("places"))
    for p in (rec.get("places") or []) if isinstance(rec, dict) else []:
        out.update(x for x in form_errors(p) if x.startswith("missing:"))
    if isinstance(rec, dict) and not rec.get("places"):
        out.add("missing:places")
    return sorted(out)


def _load(s):
    try:
        v = json.loads(s)
    except ValueError as e:
        return {"_error": "unreadable record: " + str(e)[:80]}
    return v if isinstance(v, dict) else {"_error": "record is not an object"}


def sidecar(path):
    p = path + ".prov.jsonl"
    if not os.path.exists(p):
        return []
    return [_load(l) for l in open(p, encoding="utf-8") if l.strip()]


def marks(text):
    """-> (digests of Lean marks, inline JSON records, method label present)."""
    digests, inline, method = [], [], False
    for line in text.splitlines():
        m = _MARK.match(line)
        if not m:
            continue
        v = m.group(1)
        if v == "method":
            method = True
        elif _DIGEST.fullmatch(v):
            digests.append(_DIGEST.fullmatch(v).group(1))
        elif v.startswith("{"):
            inline.append(_load(v))
        else:
            inline.append({"_error": "glc-prov mark is neither sha256:<digest>, a JSON record nor 'method'"})
    return digests, inline, method


def declarations(text):
    return [m.group(2) for m in _DECL.finditer(text)]


def records_for(path, registries=()):
    """All records that speak for one artefact file, plus what is wrong with the marks themselves."""
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError as e:
        return [], ["unreadable: " + str(e)[:60]], False
    digests, inline, method = marks(text)
    side = sidecar(path)
    recs, problems = list(inline), []
    by_digest = {}
    for r in side:
        if "_error" not in r:
            by_digest[record_digest(r)] = r
    for d in digests:
        if d in by_digest:
            recs.append(by_digest[d])
        else:
            problems.append("mark sha256:%s has no record in %s.prov.jsonl" % (d[:12], os.path.basename(path)))
    marked = {record_digest(r) for r in recs if "_error" not in r}
    recs += [r for r in side if "_error" in r or record_digest(r) not in marked]
    ap = os.path.abspath(path)
    for reg in registries:          # a list of records, or an index {file basename: [records]} (see index_registry)
        for row in (reg.get(os.path.basename(ap), []) if hasattr(reg, "get") else reg):
            f = ((row.get("artefact") or {}).get("file") or "") if isinstance(row, dict) else ""
            f = f.split(":", 1)[-1] if "@" in f.split(":", 1)[0] else f       # <repo>@<commit>:<path>
            if f and (ap == f or ap.endswith("/" + f.lstrip("/"))):
                recs.append(row)
    if path.endswith(".lean") and not method:
        named = {((r.get("artefact") or {}).get("id") or "").rsplit(".", 1)[-1] for r in recs if isinstance(r, dict)}
        for d in declarations(text):
            if d.rsplit(".", 1)[-1] not in named:
                problems.append("theorem %s has no glc-prov record" % d)
    return recs, problems, method


def index_registry(records):
    """{basename of artefact.file: [records]}: what scans over thousands of files pass as one registry."""
    idx = {}
    for r in records:
        f = ((r.get("artefact") or {}).get("file") or "") if isinstance(r, dict) else ""
        if f:
            idx.setdefault(os.path.basename(f.split(":", 1)[-1]), []).append(r)
    return idx


def check_artefact(path, src, registries=(), allow_method=False):
    """-> {ok, status, reasons, records}. ok: every record resolves and nothing is unmarked."""
    recs, problems, method = records_for(path, registries)
    if method and not recs and not problems:
        return dict(ok=allow_method, status=METHOD, reasons=["method label: no provision claim"], records=[])
    if not recs:
        return dict(ok=False, status=INVALID, reasons=problems or ["no glc-prov record (mark, sidecar or registry)"], records=[])
    prefetch_records(src, [r for r in recs if "_error" not in r])
    vs = [dict(ok=False, status=INVALID, reasons=[r["_error"]], resolution=None) if "_error" in r else check_record(r, src)
          for r in recs]
    ok = all(v["ok"] for v in vs) and not problems
    status = RESOLVED if ok else (INVALID if problems else next(v["status"] for v in vs if not v["ok"]))
    reasons = problems + sorted({x for v in vs for x in v["reasons"] if not v["ok"]})
    return dict(ok=ok, status=status, reasons=reasons, records=vs)


def check_declaration(path, decl, src, registries=()):
    """One declaration of a file (a ledger id `file:decl`): only the records whose artefact id ends with
    the declaration's name speak for it. A file with the method label makes no provision claim."""
    recs, problems, method = records_for(path, registries)
    short = decl.rsplit(".", 1)[-1]
    mine = [r for r in recs if isinstance(r, dict) and "_error" not in r
            and ((r.get("artefact") or {}).get("id") or "").rsplit(".", 1)[-1].split("#", 1)[0] == short]
    if not mine:
        if method:
            return dict(ok=False, status=METHOD, reasons=["method label: no provision claim"], records=[])
        return dict(ok=False, status=INVALID, reasons=["no glc-prov record for %s in %s" % (decl, os.path.basename(path))]
                    + [x for x in problems if decl in x][:2], records=[])
    prefetch_records(src, mine)
    vs = [check_record(r, src) for r in mine]
    ok = all(v["ok"] for v in vs)
    return dict(ok=ok, status=RESOLVED if ok else next(v["status"] for v in vs if not v["ok"]),
                reasons=sorted({x for v in vs for x in v["reasons"] if not v["ok"]}), records=vs)


def decide_parts(gate, subject, parts, log=True):
    """parts: [(identities, verdict)] of one subject -> (passes, log line). Every new part (not in the legacy register)
    must pass whatever the gate's mode; the gate's mode decides the legacy parts (report: logged, let through)."""
    m = mode(gate)
    parts = list(parts) or [([], dict(ok=False, status=INVALID, reasons=["nothing to check"]))]
    new, old = [], []
    for ids, v in parts:
        n, why = classify(ids)
        (new if n else old).append((v, why))
    bad_new = [(v, w) for v, w in new if not v["ok"]]
    bad_old = [(v, w) for v, w in old if not v["ok"]]
    passes = not bad_new and (m == "report" or not bad_old)
    bad = bad_new + bad_old
    eff = "enforce" if (m == "enforce" or new) else "report"
    line = {"t": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "gate": gate, "mode": eff,
            "subject": subject, "ok": not bad, "status": RESOLVED if not bad else bad[0][0]["status"],
            "reasons": [x for v, _ in bad for x in v["reasons"]][:6], "gate_mode": m, "new": len(new), "new_refused": len(bad_new),
            "legacy": len(old), "why": (bad_new or new or old)[0][1]}
    if not passes:
        line["refused"] = True
    if log:
        try:
            with open(LOG, "a", encoding="utf-8") as f:
                fcntl.flock(f, fcntl.LOCK_EX)
                f.write(json.dumps(line, ensure_ascii=False) + "\n")
        except OSError:
            pass
    return passes, line


def decide(gate, subject, verdict, log=True, identities=None):
    """Apply the gate's mode and the new-artefact rule -> (passes, log line). In report mode a refusal of a legacy
    artefact passes and is logged; a new artefact (or one shown without identities) must resolve."""
    return decide_parts(gate, subject, [(identities or [], verdict)], log=log)


def gate_artefact(gate, subject, path, src, decl=None, allow_method=False, registries=()):
    """One artefact file (or one declaration of it) through a gate -> (passes, log line, verdict). A Lean file is decided
    per theorem: its new theorems must resolve; its legacy theorems follow the gate's mode. A problem of the file's marks
    that names no theorem counts against the new theorems too."""
    if decl:
        v = check_declaration(path, decl, src, registries)
        if allow_method and v["status"] == METHOD:
            v = dict(v, ok=True)
        passes, line = decide(gate, subject, v, identities=file_identities(path, decl))
        return passes, line, v
    v = check_artefact(path, src, registries, allow_method=allow_method)
    if not path.endswith(".lean") or v["ok"] or v["status"] == METHOD or mode(gate) == "enforce":
        passes, line = decide(gate, subject, v, identities=file_identities(path))
        return passes, line, v
    try:
        ds = lean_declarations(open(path, encoding="utf-8", errors="replace").read())
    except OSError:
        ds = []
    if not ds:
        passes, line = decide(gate, subject, v, identities=file_identities(path))
        return passes, line, v
    recs, problems, _ = records_for(path, registries)
    loose = [x for x in problems if not x.startswith("theorem ")] + [r["_error"] for r in recs if isinstance(r, dict) and "_error" in r]
    parts = []
    for d in ds:
        vd = check_declaration(path, d["name"], src, registries)
        if allow_method and vd["status"] == METHOD:
            vd = dict(vd, ok=True)
        if loose and vd["ok"]:
            vd = dict(vd, ok=False, status=INVALID, reasons=loose[:4])
        parts.append(([decl_identity(d)], vd))
    passes, line = decide_parts(gate, subject, parts)
    return passes, line, v


__all__ = ["SCHEMA", "mode", "check_record", "check_artefact", "check_declaration", "records_for", "decide", "decide_parts",
           "gate_artefact", "classify", "new_policy", "file_identities", "record_identities", "lean_declarations", "missing_keys"]
