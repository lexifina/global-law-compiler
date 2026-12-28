"""One way to state and check a claim, shared by the Z3 proofs of this folder.

    from claim import check, done
    check('no value satisfies both rows', 'unsat', x < 8, x > 8)
    done()

Every check names the answer it expects. Any other answer, `unknown` or a time-out ends the script with exit 1.
Each query runs under two random seeds. PROOF_SEEDS=3,11 chooses other seeds. PROOF_SECOND=1 also asks cvc5; an opposite answer fails.
A control is a check on a changed rule whose expected answer is the opposite one; give it `control=True`.
A script with no control does not finish: done() refuses it.
"""
import os, sys
import z3

SEEDS = [int(s) for s in os.environ.get('PROOF_SEEDS', '1,2').split(',')]
SECOND = bool(os.environ.get('PROOF_SECOND'))
LIMIT = int(os.environ.get('PROOF_LIMIT_MS', '60000'))
LIMIT_2 = int(os.environ.get('PROOF_SECOND_LIMIT_MS', '20000'))
COUNT = {'checks': 0, 'controls': 0, 'no answer': 0}


def fail(text):
    print('FAIL', text); sys.stdout.flush(); sys.exit(1)


def _cvc5(text):
    import cvc5
    tm = cvc5.TermManager(); s = cvc5.Solver(tm); s.setOption('tlimit-per', str(LIMIT_2)); p = cvc5.InputParser(s)
    p.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6, '(set-logic ALL)\n' + text + '\n(check-sat)', 'q'); out = ''
    while not (c := p.nextCommand()).isNull(): out += c.invoke(s, p.getSymbolManager())
    return out.strip()


def check(name, want, *facts, control=False, tactic=None):
    """Ask whether the facts can hold together; return a model when they can."""
    assert want in ('sat', 'unsat'); model = None
    facts = [f for g in facts for f in (g if isinstance(g, (list, tuple)) else [g])]
    for seed in SEEDS:
        z3.set_param('smt.random_seed', seed); z3.set_param('sat.random_seed', seed)
        s = z3.Tactic(tactic).solver() if tactic else z3.Solver()
        s.set(timeout=LIMIT)
        s.add(*facts); text = s.sexpr() if SECOND and seed == SEEDS[0] else ''
        got = str(s.check())
        if got != want: fail(f'{name}: {got}, expected {want} (seed {seed})' + (f', model {s.model()}' if got == 'sat' else ''))
        if got == 'sat':
            model = s.model()
            if not all(z3.is_true(model.eval(f, model_completion=True)) for f in facts if isinstance(f, z3.BoolRef) and not has_quantifier(f)):
                fail(f'{name}: the model does not satisfy the facts')
        if text:
            second = _cvc5(text)
            if second.startswith('unknown'): COUNT['no answer'] += 1        # it gives up on some questions with "for all"; never counted as agreement
            elif second != want: fail(f'{name}: cvc5 says {second or "nothing"}')
    COUNT['controls' if control else 'checks'] += 1
    print(('control ' if control else 'ok ') + f'{name}: {want}')
    return model


def always(name, claim, *given):
    """The claim holds in every case that meets the given facts, and such a case exists."""
    given = [f for g in given for f in (g if isinstance(g, (list, tuple)) else [g])]
    if given: check(name + ' (the premises can hold)', 'sat', *given)
    check(name, 'unsat', *given, z3.Not(claim))


def control(name, want, *facts): return check(name, want, *facts, control=True)


def equal(name, got, want, control=False):
    if got != want: fail(f'{name}: {got!r}, expected {want!r}')
    COUNT['controls' if control else 'checks'] += 1; print(('control ' if control else 'ok ') + f'{name}: {got!r}')


def number(model, term): return model.eval(term, model_completion=True).as_long()


def has_quantifier(e):
    seen, todo = set(), [e]
    while todo:
        t = todo.pop()
        if t.get_id() in seen: continue
        seen.add(t.get_id())
        if z3.is_quantifier(t): return True
        todo += t.children()
    return False


def done():
    if not COUNT['checks'] or not COUNT['controls']: fail('a proof needs a check and a control')
    print(f"OK {COUNT['checks']} checks, {COUNT['controls']} controls, seeds {SEEDS}{f", cvc5 agrees on all but {COUNT['no answer']} it cannot answer" if SECOND else ''}")
