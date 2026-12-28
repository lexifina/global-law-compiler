"""Expected answer of every SMT-LIB check under formal/z3 and formal/admission, and one planted fault per file.

Usage: python3 -IB tools/proof_answers.py Z3_BINARY [--seeds 0,7] [--cvc5] [--jobs 2]
Exits non-zero when a check does not give the answer stated in proof_answers_key.py, on unknown, a timeout or a solver
error, when a file has no key or a key no file, and when a planted fault still gives the stated answers.
The key was recorded from Z3 5.5.0; --cvc5 confirms it with a second solver, except for the files in ONE_SOLVER.
The admission reviews hold copies of the gate cards; each copy must be byte for byte the card with the same number.
It states what a solver must answer. It does not say that an encoding is what a law says.
"""
import argparse, concurrent.futures, re, subprocess, sys
from pathlib import Path

FORMAL = Path(__file__).resolve().parents[1] / 'formal'
COPY = re.compile(r'admission/gate-patch/review2/[A-Z]/w/proofs/(gate/cards/[^/]+)')
SHORT = {'sat': 's', 'unsat': 'u'}
ONE_SOLVER = {
    'improved/z3-many-reach-unk-910dffce0fa0/panel.smt2': 'finite-domain logic that only Z3 reads',
    'improved/z3-mixed-mixed-unk-6a6cccb497d8/panel.smt2': 'sums of one term, which cvc5 refuses',
    'improved/z3-detect-unique-unk-3371f7e09a46/peer.smt2': 'cvc5 gives no answer in 60 s',
    'improved/z3-w07-mixed-unk-aeea341cb374/panel.smt2': 'cvc5 gives no answer in 60 s'}
SECOND = r'''
import sys, cvc5
manager = cvc5.TermManager()
solver = cvc5.Solver(manager)
for option in ('produce-models', 'incremental'):
    solver.setOption(option, 'true')
symbols = cvc5.SymbolManager(manager)
parser = cvc5.InputParser(solver, symbols)
parser.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6, sys.stdin.read(), 'input')
while True:
    command = parser.nextCommand()
    if command.isNull():
        break
    name = command.getCommandName()
    if name.startswith('get-') or name == 'set-option':
        continue
    said = str(command.invoke(solver, symbols)).strip()
    if name.startswith('check-sat'):
        print(said)
    elif 'error' in said:
        sys.exit(said[:200])
'''


def key():
    scope = {}
    text = Path(__file__).with_name('proof_answers_key.py').read_text()
    exec(compile(text, 'proof_answers_key.py', 'exec'), scope)
    rows = {}
    for line in scope['KEY'].strip().splitlines():
        name, answers, old, new, nth = line.split('\t')
        rows[name] = (''.join(c * int(n or 1) for c, n in re.findall(r'([su])(\d*)', answers)), old, new, int(nth))
    return rows


def letters(out):
    return ''.join(SHORT.get(l, '?') for l in out.splitlines() if l in ('sat', 'unsat', 'unknown', 'timeout'))


def ask(binary, text, seed, fault=False):
    r = subprocess.run([binary, '-smt2', '-T:60', f'smt.random_seed={seed}', f'sat.random_seed={seed}', '-in'],
                       input=text, capture_output=True, text=True, timeout=120)
    errors = [l for l in r.stdout.splitlines() if l.startswith('(error')]
    if fault:  # a check turned unsat by the fault has no model to print
        errors = [l for l in errors if 'model is not available' not in l]
    elif r.returncode:
        errors.append(f'exit {r.returncode}')
    return letters(r.stdout), errors


def second(text):
    try:
        r = subprocess.run([sys.executable, '-B', '-c', SECOND], input=text, capture_output=True, text=True, timeout=60)
    except subprocess.TimeoutExpired:
        return '', ['timeout']
    return letters(r.stdout), [r.stderr[-160:]] if r.returncode else []


def planted(text, old, new, nth):
    at = -1
    for _ in range(nth + 1):
        at = text.index(old, at + 1)
    return text[:at] + new + text[at + len(old):]


def main():
    p = argparse.ArgumentParser()
    p.add_argument('z3')
    p.add_argument('--seeds', default='0,7')
    p.add_argument('--jobs', type=int, default=2)
    p.add_argument('--cvc5', action='store_true')
    a = p.parse_args()
    have = {str(f.relative_to(FORMAL)).removeprefix('z3/'): f
            for d in ('z3', 'admission') for f in sorted((FORMAL / d).rglob('*.smt2'))}
    want = key()
    bad, copies = [], 0
    for n in sorted(have.keys() - want.keys()):
        twin = COPY.fullmatch(n)
        twin = twin and have.get('admission/' + twin[1])
        if twin and twin.read_bytes() == have[n].read_bytes():
            copies += 1
        else:
            bad.append(f'no key: {n}')
    bad += [f'no file: {n}' for n in sorted((want.keys() | ONE_SOLVER.keys()) - have.keys())]
    names = sorted(have.keys() & want.keys())

    def check(name):
        text = have[name].read_text()
        answers, old, new, nth = want[name]
        runs = [(f'seed {s}', ask(a.z3, text, s)) for s in a.seeds.split(',')]
        if a.cvc5 and name not in ONE_SOLVER:
            runs.append(('cvc5', second(text)))
        out = [f'{name} {who}: stated {answers[:60]} got {got[:60]} {errors[:1]}'
               for who, (got, errors) in runs if got != answers or errors]
        got, errors = ask(a.z3, planted(text, old, new, nth), 0, True)
        if errors or len(got) != len(answers) or '?' in got:
            out.append(f'{name}: the planted fault does not run: {got[:60]} {errors[:1]}')
        elif got == answers:
            out.append(f'{name}: planted fault not detected')
        return out
    with concurrent.futures.ThreadPoolExecutor(a.jobs) as pool:
        for out in pool.map(check, names):
            bad += out
    checks = sum(len(want[n][0]) for n in names)
    sat = sum(want[n][0].count('s') for n in names)
    print(f'files {len(names)} copies {copies} checks {checks} sat {sat} unsat {checks - sat} seeds {a.seeds} '
          f'second solver {len(names) - len(ONE_SOLVER) if a.cvc5 else 0} planted faults {len(names)} failures {len(bad)}')
    for b in bad:
        print('FAIL', b)
    return 1 if bad or not names else 0


if __name__ == '__main__':
    sys.exit(main())
