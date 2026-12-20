"""Operational recall: a sequence of titled articles is not an opaque body."""
import pytest


@pytest.mark.parametrize('ordinal,space,count', [('º', '    ', 8), ('º', ' ', 3),
                                                 ('º', '\t', 6), ('°', ' ', 5),
                                                 ('º°', '\t', 6), ('°', '\t', 5)])
def test_article_runs(ordinal, space, count):
    pytest.importorskip('lawlint.adapters.core')
    adapter = pytest.importorskip('compiler.frontends.repoact.adapter')
    lines = ['# Ley', '', 'EL CONGRESO SANCIONA CON FUERZA DE LEY:', '']
    for i in range(1, count + 1):
        body = 'Amplíase la estimación.' if i < count else 'Comuníquese al Poder Ejecutivo.'
        lines.append(f'Artículo {i}{ordinal[min(i, len(ordinal))-1]}.-{space}{body}')
        if i == 1:
            lines.extend(['1. Uno', '2. Dos', '3. Tres'])
        lines.append('')
    parsed, _, _, _, chunks, _ = adapter.layout('\n'.join(lines))
    starts = [parsed[c['a']] for c in chunks if adapter._kind(c['path']) == 'provision']
    assert starts == [line for line in lines if line.startswith('Artículo ')]
    for chunk in chunks:
        if adapter._kind(chunk['path']) == 'provision':
            # The parser may classify on a simplified line, not cite it.
            literal = parsed[chunk['a']].split('.-', 1)[0]
            label = chunk['label_raw'] or ''
            assert label.startswith(literal) and parsed[chunk['a']].startswith(label)
