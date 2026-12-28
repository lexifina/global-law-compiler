"""Rebuild every Lean file under proofs/lean from this repository alone, and report pass or fail for each.

    python3 -IB proofs/lean/replay.py [--jobs N] [--cache DIR] [--only TEXT ...] [--timeout S] [--tsv FILE]

A pass means: Lean 4.35.0 accepts the file with a bounded address space and time, no declaration of the file (or
anything it uses) depends on an axiom beyond propext, Classical.choice and Quot.sound, and there is no `sorry`.
Files listed in replay.json under "controls" are planted faults: they must be REFUSED, with the stated text in the
error, and a control that is accepted (or refused for another reason) fails the run. Imports are looked up in this
order: the folders above the file (inside proofs/lean), the extra roots that replay.json gives for its folder,
proofs/lean/lib, formal/lean/juris. Nothing outside the repository and the Lean toolchain is read. Exit 0 only when
every file passes and every control is refused. Built files are kept in the cache by content and Lean options, so a second run is quick (a run cut off
by time or memory is not kept)."""
import argparse, concurrent.futures as cf, hashlib, json, os, re, resource, shutil, subprocess, sys, tempfile, threading, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
CORE = ('Init', 'Std', 'Lean', 'Lake')
IMPORT = re.compile(r'^(?:public\s+)?import\s+(?:all\s+)?([^\s-]\S*)', re.M)
ALLOWED = {'propext', 'Classical.choice', 'Quot.sound'}
AUDIT = '''import Lean
import %s
open Lean
run_cmd
  let env ← getEnv
  let some i := env.getModuleIdx? `%s | throwError "module missing"
  let mut ax : NameSet := {}
  let mut n : Nat := 0
  for c in env.header.moduleData[i]!.constNames do
    ax := (← collectAxioms c).foldl (fun s a => s.insert a) ax
    if let some (.thmInfo _) := env.find? c then
      if (← findDeclarationRanges? c).isSome then n := n + 1
  logInfo m!"AUDIT {n} {ax.toArray}"
'''


def config():
    c = json.loads((HERE / 'replay.json').read_text(encoding='utf-8'))
    return c.get('roots', {}), c.get('controls', {}), c.get('slow', {})


ROOTS, CONTROLS, SLOW = config()


def roots(f):
    f = f.resolve(); out = []
    d = f.parent
    while d != HERE and HERE in d.parents:
        out.append(d); d = d.parent
    rel = f.relative_to(HERE).as_posix() if HERE in f.parents else ''
    for k in sorted(ROOTS, key=len, reverse=True):
        if rel.startswith(k): out += [REPO / r for r in ROOTS[k]]
    if REPO / 'formal' in f.parents:  # a formal package resolves inside itself
        out.append(REPO.joinpath(*f.relative_to(REPO).parts[:3]))
    return out + [HERE / 'lib', REPO / 'formal/lean/juris']


def limits():
    resource.setrlimit(resource.RLIMIT_AS, (ARGS.mem << 30, ARGS.mem << 30))


def call(cmd, env, timeout):
    p = subprocess.Popen(cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, preexec_fn=limits, start_new_session=True)
    try: out, _ = p.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, 9); p.communicate(); return -9, f'error: no answer within {timeout} s'
    return p.returncode, out.decode('utf-8', 'replace')


def restates(p, m):
    """A file that imports the very module it is found under only restates it: the module itself is further down the search order."""
    return m in IMPORT.findall(re.sub(r'/-.*?-/', '', p.read_text(encoding='utf-8'), flags=re.S))


class Builder:
    def __init__(self, cache):
        self.cache = Path(cache).resolve(); self.cache.mkdir(parents=True, exist_ok=True)
        self.lean = shutil.which('lean') or str(Path.home() / '.elan/toolchains/leanprover--lean4---v4.35.0/bin/lean')
        self.version = subprocess.run([self.lean, '--version'], capture_output=True, text=True).stdout.strip()
        if 'version 4.35.0' not in self.version: raise SystemExit('Lean 4.35.0 is required, found: ' + self.version)
        self.locks, self.guard, self.memo = {}, threading.Lock(), {}

    def deps(self, f):
        """module name -> source path, for every import that is not part of the toolchain"""
        out, missing = {}, []
        for m in IMPORT.findall(re.sub(r'/-.*?-/', '', f.read_text(encoding='utf-8'), flags=re.S)):
            if m.split('.')[0] in CORE: continue
            hit = next((p for r in roots(f) if (p := r.joinpath(*m.split('.')).with_suffix('.lean')).is_file() and p.resolve() != f.resolve() and not restates(p, m)), None)
            if hit: out[m] = hit
            else: missing.append(m)
        return out, missing

    def build(self, f, module, trail=()):
        """-> dict(ok, seconds, theorems, error, key, closure {module: key})"""
        f = f.resolve()
        if f in trail: return {'ok': False, 'error': 'import cycle', 'closure': {}, 'key': ''}
        with self.guard: lock = self.locks.setdefault((f, module), threading.Lock())
        with lock:
            if (f, module) in self.memo: return self.memo[f, module]
            r = self._build(f, module, trail + (f,)); self.memo[f, module] = r
            return r

    def _build(self, f, module, trail):
        deps, missing = self.deps(f)
        if missing: return {'ok': False, 'error': 'missing import: ' + ' '.join(missing), 'closure': {}, 'key': ''}
        closure = {}
        for m, p in deps.items():
            r = self.build(p, m, trail)
            if not r['ok']: return {'ok': False, 'error': f"import {m} fails: {r['error']}"[:600], 'closure': {}, 'key': ''}
            for a, b in {**r['closure'], m: r['key']}.items():
                if closure.setdefault(a, b) != b: return {'ok': False, 'error': f'two different modules named {a}', 'closure': {}, 'key': ''}
        # a formal package is built with its own options: with one thread per declaration the heartbeat limit counts more work
        options = ['-j1'] + ([] if REPO / 'formal' in f.parents else ['-DElab.async=false'])
        key = hashlib.sha256('\n'.join([self.version, *options, AUDIT, module, f.read_text(encoding='utf-8')] + [f'{a} {b}' for a, b in sorted(closure.items())]).encode()).hexdigest()[:32]
        rec = self.cache / (key + '.json')
        if rec.is_file(): return {**json.loads(rec.read_text()), 'closure': closure, 'key': key, 'cached': True}
        with tempfile.TemporaryDirectory(dir=self.cache) as td:
            td = Path(td)
            for a, b in closure.items():
                t = td.joinpath(*a.split('.')).with_suffix('.olean'); t.parent.mkdir(parents=True, exist_ok=True); t.symlink_to(self.cache / (b + '.olean'))
            o = td.joinpath(*module.split('.')).with_suffix('.olean'); o.parent.mkdir(parents=True, exist_ok=True)
            parts = module.split('.'); top = f.parents[len(parts) - 1] if list(f.with_suffix('').parts[-len(parts):]) == parts else f.parent
            env = {**os.environ, 'LEAN_PATH': str(td), 'LEAN_NUM_THREADS': '1'}; t0 = time.time()
            limit = max([ARGS.timeout] + [s for k, s in SLOW.items() if f.as_posix().endswith(k)])
            code, out = call([self.lean, *options, '-R', str(top), '-o', str(o), str(f)], env, limit)
            r = {'ok': code == 0, 'seconds': round(time.time() - t0, 1), 'theorems': 0, 'error': ''}
            if code: r['error'] = next((l for l in out.splitlines() if 'error' in l), out[-300:] or f'exit {code}')[-600:]; r['log'] = out[-4000:]
            elif 'declaration uses `sorry`' in out: r.update(ok=False, error='uses sorry')  # no sorry is accepted
            else:
                (td / 'A.lean').write_text(AUDIT % (module, module), encoding='utf-8')
                code, out = call([self.lean, '-j1', str(td / 'A.lean')], env, limit)
                m = re.search(r'AUDIT (\d+) \[(.*?)\]', out, re.S)
                if code or not m: r.update(ok=False, error='axiom audit failed: ' + out[-300:])
                else:
                    r['theorems'] = int(m[1]); extra = {x.strip() for x in m[2].split(',') if x.strip()} - ALLOWED
                    if extra: r.update(ok=False, error='axioms: ' + ' '.join(sorted(extra)))
            if r['ok']: os.replace(o, self.cache / (key + '.olean'))
        if r['ok'] or '.lean:' in r['error']: rec.write_text(json.dumps(r))
        return {**r, 'closure': closure, 'key': key}


def module_name(f):
    """A file is built under its own name, or its dotted name when its folder path starts a module tree it is imported by."""
    rel = f.relative_to(HERE / 'lib') if HERE / 'lib' in f.parents else Path(f.name)
    s = '.'.join(rel.with_suffix('').parts)
    return s if re.fullmatch(r'[A-Za-z_][\w.]*', s) and '.' not in f.stem else 'M_' + hashlib.sha256(f.name.encode()).hexdigest()[:12]


def main():
    files = sorted(p for p in HERE.rglob('*.lean') if '.lake' not in p.parts)
    if ARGS.only: files = [f for f in files if any(t in f.relative_to(HERE).as_posix() for t in ARGS.only)]
    b = Builder(ARGS.cache); rows = []; bad = 0
    def one(f):
        rel = f.relative_to(HERE).as_posix(); r = b.build(f, module_name(f)); want = CONTROLS.get(rel)
        if want is None: return rel, 'pass' if r['ok'] else 'FAIL', r
        whole = r['error'] + r.get('log', '')
        return rel, 'refused' if not r['ok'] and want in whole and 'missing import' not in whole else 'CONTROL NOT REFUSED', r
    with cf.ThreadPoolExecutor(ARGS.jobs) as ex:
        for rel, status, r in ex.map(one, files):
            rows.append((rel, status, r.get('theorems', 0), r.get('seconds', 0), r['error'].replace('\n', ' ')[:400]))
            if status not in ('pass', 'refused'): bad += 1; print(status, rel, rows[-1][4][-300:], flush=True)
    if ARGS.tsv: Path(ARGS.tsv).write_text(''.join('\t'.join(map(str, r)) + '\n' for r in rows), encoding='utf-8')
    n = lambda s: sum(r[1] == s for r in rows)
    print(f"{len(rows)} files: {n('pass')} pass ({sum(r[2] for r in rows if r[1] == 'pass')} theorems), {n('refused')} controls refused, {bad} failed")
    unused = [c for c in CONTROLS if not (HERE / c).is_file()]
    if unused: print('controls without a file:', *unused); bad += 1
    return 1 if bad or not rows else 0


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--jobs', type=int, default=2); ap.add_argument('--mem', type=int, default=12, help='address space per process, GiB')
    ap.add_argument('--cache', default=str(REPO / '.lake/replay')); ap.add_argument('--timeout', type=int, default=600)
    ap.add_argument('--only', nargs='*'); ap.add_argument('--tsv'); ARGS = ap.parse_args()
    sys.exit(main())
