"""An inline quoted term ending a line cannot terminate the outer insertion."""
import pytest


@pytest.mark.parametrize("index", range(3))
@pytest.mark.parametrize("use_term", [True, False])
@pytest.mark.parametrize("left,right", [
    ('«', '»'),
    pytest.param('"', '"', marks=pytest.mark.xfail(reason="FLAG-10234", raises=AssertionError)),
])
def test_two_inserted_articles(index, use_term, left, right):
    try:
        from compiler.frontends.multilang.labels import segment
    except ModuleNotFoundError as exc:
        if exc.name in ("compiler.frontends", "compiler.frontends.multilang"):
            pytest.skip(str(exc))
        raise
    cases = [
        ('fr', 'est remplacé par ce qui suit', 'Le mot "avis"'),
        ('nl', 'wordt vervangen als volgt', 'Het woord "advies"'),
        ('de', 'wird wie folgt ersetzt', 'Das Wort "Bescheid"'),
    ]
    lang, formula, term = cases[index]
    text = term if use_term else "X."
    lines = [f'Art. 1. X {formula} : {left}', f'Art. 7. {text}',
             f'Art. 8. Y.{right}.', 'Art. 2. Z.']
    got = [(r['key'], r['scope']) for r in segment('\n'.join(lines), lang)]
    scope = ['art:1', 'quote:_1']
    assert got == [('1', []), ('7', scope), ('8', scope), ('2', [])]
