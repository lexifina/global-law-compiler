# glc-prov: method
"""Force the solver to answer "unknown" and require that no Python caller turns it into a verdict.

Usage: python3 -IB tools/proof_unknown.py    (a Python with z3 and cvc5)
Every caller under formal/z3 that asks the solver through its Python interface is called with a question it can answer. It is
run twice: with the real solver it must decide, and with a solver that only says "unknown" it must return its own undecided
value or raise. formal/z3/questions/bench.py compares the text of the answer with "unsat" (lines 15 and 19), so it reports
"unknown" as "no duplicate". It is pinned and stays as it is; it is the planted fault here, and this check must catch it.
"""
import os
import sys
from contextlib import contextmanager
from pathlib import Path

import z3

HERE = Path(__file__).resolve().parents[1] / 'formal/z3'
real = z3.Solver.check


@contextmanager
def silent():
    z3.Solver.check = lambda self, *a: z3.unknown
    try:
        yield
    finally:
        z3.Solver.check = real


def load(folder, name):
    """Folders use the same module names, so each is loaded with only its own folder in view."""
    path = HERE / folder
    for k in [k for k, m in sys.modules.items() if str(HERE) in str(getattr(m, '__file__', None))]:
        del sys.modules[k]
    sys.path[:] = [p for p in sys.path if not p.startswith(str(HERE))]
    sys.path.insert(0, str(path)); os.chdir(path)
    return __import__(name)


def cases():
    """Folder, module, name, call, and the test for an undecided result."""
    none = lambda x: x is None
    yield 'questions', 'logic', 'sat', lambda m: m.check('sat', [[1], [-1]]), none
    yield 'questions', 'logic', 'fixed', lambda m: m.check('fixed', ['T', '1']), none
    yield 'questions', 'logic', 'diff', lambda m: m.check('diff', [[0, 1, -1], [1, 0, -1]]), none
    yield 'questions', 'single', 'sat', lambda m: m.smt('sat', [[1], [-1]]), none
    yield 'questions', 'single', 'dup', lambda m: m.smt('dup', [['a', 'a']]), none
    reach = 'improved/z3-many-reach-unk-910dffce0fa0'
    for folder in ('questions', reach, reach + '/walk-v1'):
        for name in ('quantify', 'eager', 'sparse', 'lazy', 'rebuild', 'incremental', 'cores'):
            yield folder, 'many', name, lambda m, n=name: m.decide(n, 2, [(0, 1)], [(0, 1)]), \
                lambda x: not [y for y in x['ys'] if y is not None]
    # two limits in hours compared, and a sum of facts sought that contradicts itself: no hint is the undecided value
    yield 'questions/conjunction', 'resolve', 'oracle', lambda m: m.oracle(24, False, False, False, False)[0], none
    yield 'compose', 'lia', 'find', lambda m: m.find([(1, [])]), lambda x: x == []
    for name in ('idl', 'z3'):
        yield 'questions', 'bench', 'cycle ' + name, lambda m, n=name: m.do('cycle', n, 4, 'gen'), none
    yield 'questions', 'bench', 'blocks', lambda m: m.do('blocks', 'z3', 1, 'gen'), none
    yield 'questions', 'bench', 'duplicate', lambda m: m.do('duplicate', 'z3', 4, 'gen'), none
    q = dict(size=5, quorum=3, ratio='1/2')
    yield 'strong', 'strong', 'vote', lambda m: m._run('A', 'vote', q), none

    def engine(m):
        class Problem:
            bg = []
            def vars(self, f): return set()
        return m.Engine(Problem()).check((), [('claim', False)])['result']
    yield 'compose', 'solve', 'engine', engine, lambda x: x == 'unknown'


def main():
    caught, bad, n = [], [], 0
    for folder, module, name, call, undecided in cases():
        m = load(folder, module); label = f'{folder}/{module}.py {name}'; n += 1
        # a vote that can pass has nothing to report, so its decided value is also None: the real run only has to finish
        if undecided(call(m)) and folder != 'strong': bad.append(label + ': undecided with the real solver')
        with silent():
            try: x = call(m); ok = undecided(x) and folder != 'strong'
            except (ValueError, AssertionError, RuntimeError) as e: ok, x = True, repr(e)
        if not ok: (caught if label == 'questions/bench.py duplicate' else bad).append(f'{label}: unknown became {x!r}')
    if len(caught) != 1: bad.append('the planted fault was not caught')
    print(f'{n} callers asked, {len(caught)} known fault caught, {len(bad)} failed')
    for b in bad: print('FAIL', b)
    return bool(bad)


if __name__ == '__main__':
    sys.exit(main())
