"""Replay every solver proof of this folder from a fresh clone.

    pip install z3-solver==5.5.0.0 numpy      (add cvc5==1.5.0 for --second)
    python proofs/z3/replay.py                all of it, 4 processes
    python proofs/z3/replay.py stream improver/dates --jobs 2 --seeds 7,8

Scripts (*.py): exit 0 is needed; each states its expected answers itself (lib/claim.py) and ends with exit 1 on any other
answer, on `unknown` and on a time-out. SMT-LIB files (*.smt2): each `(check-sat)` is preceded by a line
`; expect: sat` or `; expect: unsat`, and the answers must be those. Recorded questions: questions/replay.py.
A file with a line `# not-a-proof: reason` or `# withdrawn: reason` is listed with its reason and not counted.
Exit 1 if anything fails or lacks an expected answer.
"""
import argparse, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKIP = {'lib', '__pycache__'}


def smt(path, seeds, second):
    import z3
    text = path.read_text(encoding='utf8'); want = re.findall(r'^; expect: (sat|unsat)\b', text, re.M)
    if not want or len(want) != text.count('(check-sat)'): return 'no expected answer for each (check-sat)'
    if len(set(want)) < 2: return 'needs a query of each kind: sat (premises can hold, or the control) and unsat'
    for seed in seeds:
        context = z3.Context()  # kept in a name: the string call needs it alive
        got = z3.Z3_eval_smtlib2_string(context.ref(), f'(set-option :smt.random_seed {seed})(set-option :sat.random_seed {seed})(set-option :timeout 60000)\n' + text).split()
        got = [g for g in got if g in ('sat', 'unsat', 'unknown', 'timeout')]
        if got != want: return f'{got}, expected {want} (seed {seed})'
    if second:
        run = subprocess.run([sys.executable, '-c', CVC5, str(path)], capture_output=True, text=True, timeout=600)
        got = [g for g in run.stdout.split() if g in ('sat', 'unsat', 'unknown')]
        if len(got) != len(want) or any(g not in (w, 'unknown') for g, w in zip(got, want)): return f'cvc5: {got or run.stderr[-200:]}, expected {want}'
    return ''


CVC5 = '''
import cvc5, sys
tm = cvc5.TermManager(); s = cvc5.Solver(tm); s.setOption('tlimit-per', '60000'); s.setOption('incremental', 'true'); p = cvc5.InputParser(s)
text = open(sys.argv[1], encoding='utf8').read()
p.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6, ('' if '(set-logic' in text else '(set-logic ALL)\\n') + text, 'q')
while not (c := p.nextCommand()).isNull(): print(c.invoke(s, p.getSymbolManager()))
'''


def one(path, a):
    start = time.time(); head = path.read_text(encoding='utf8')[:3000]
    note = re.search(r'^[#;] (not-a-proof|withdrawn): (.*)', head, re.M)
    if note: return path, note[1], note[2], 0
    if path.suffix == '.smt2': why = smt(path, a.seeds, a.second); last = ''
    else:
        env = {**os.environ, 'PROOF_SEEDS': ','.join(map(str, a.seeds)), 'PYTHONDONTWRITEBYTECODE': '1', **({'PROOF_SECOND': '1'} if a.second else {})}
        try:
            run = subprocess.run([sys.executable, path.name], cwd=path.parent, env=env, capture_output=True, text=True, timeout=a.limit)
            last = (run.stdout.strip().splitlines() or [''])[-1]
            why = '' if run.returncode == 0 and last.startswith('OK') else (last if run.returncode else 'no OK line: ' + last) + ' ' + run.stderr[-300:]
        except subprocess.TimeoutExpired: why, last = f'over {a.limit} s', ''
    return path, 'FAIL' if why else 'ok', why or last, time.time() - start


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('where', nargs='*', default=['.']); p.add_argument('--jobs', type=int, default=4); p.add_argument('--second', action='store_true')
    p.add_argument('--seeds', default='1,2', type=lambda s: [int(x) for x in s.split(',')]); p.add_argument('--limit', type=int, default=300)
    a = p.parse_args(); files = set(); questions = False
    for w in a.where:
        w = (HERE / w).resolve()
        for f in [w] if w.is_file() else [*w.rglob('*.py'), *w.rglob('*.smt2')]:
            part = f.relative_to(HERE).parts
            if part[0] == 'questions': questions = True
            elif len(part) > 1 and not SKIP & set(part): files.add(f)
    count = {}
    with ThreadPoolExecutor(a.jobs) as pool:
        for path, state, text, took in pool.map(lambda f: one(f, a), sorted(files)):
            count[state] = count.get(state, 0) + 1
            print(f'{state:12} {path.relative_to(HERE).as_posix()}  {text}' + (f'  {took:.1f}s' if took else ''), flush=True)
    bad = count.get('FAIL', 0)
    if questions:
        run = subprocess.run([sys.executable, str(HERE / 'questions/replay.py'), '--jobs', str(a.jobs), '--seed', str(a.seeds[0])] + (['--second'] if a.second else []))
        bad += run.returncode != 0
    print(', '.join(f'{n} {s}' for s, n in sorted(count.items()))); return 1 if bad else 0


if __name__ == '__main__': sys.exit(main())
