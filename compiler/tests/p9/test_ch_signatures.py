"""Closing blocks are not part of a Swiss article, even in single-file exports."""
import pytest
from compiler.frontends.multilang import adapter
from glcv import keys


def parse(body):
    out = {}
    data = ('# Art. 11 Schlussbestimmungen\n\n' + body + '\n').encode()
    adapter.emit(out, 'CH', '0.123/art-011.md', data, keys, 'test', '0.123')
    return [(n['kind'], n['parent_key'], data[a:b].decode().strip()) for n in out['node']
            for _, a, b, _ in n['segments']]


@pytest.mark.parametrize('sign', [
    'Gegeben zu Paris, am 20. Mai 1976.',
    '  - Für den Schweizerischen Bundesrat: […] | Für die Regierung der Slowakischen Republik: […]',
    'Geschehen zu Bern am 10. Juni 2024 in zwei Originalen.\n\nFür die Schweiz:\n[…]\nFür die andere Partei:\n[…]',
    'Unterzeichnet in Bern am 20. Dezember 2007.\n\n  - Für die Schweizerische Eidgenossenschaft: […]',
    'Für das Eidgenössische Finanzdepartement der Schweizerischen Eidgenossenschaft: […]',
    'Geschehen zu Basel am 21. September 2000 in dreifacher Urschrift.',
    'Zu Urkund dessen haben die Bevollmächtigten das Abkommen unterzeichnet.\n\nSo geschehen in Bern am 2. Juli 2021.',
    '  - Für die Schweiz: […] | Für die andere Partei: […]',
    'Pour le Conseil fédéral suisse: […] | Pour la République: […]',
    'Per il Consiglio federale svizzero: […] | Per la Repubblica: […]',
])
def test_signature_outside_article(sign):
    body = 'Für den Vollzug gilt Artikel 3.'
    rows = parse(body + '\n\n' + sign)
    root = rows[1][1]
    assert rows[1] == ('provision', root, body)
    assert rows[3:] == [('signature', root, sign.strip())]


@pytest.mark.parametrize('body', [
    'Unterzeichnet in zwei Exemplaren wird der Vertrag von beiden Parteien.',
    'Geschehen ist dies am 1. Januar 2020.',
    'Für die Schweizerische Eidgenossenschaft: die zuständige Behörde.',
    'Für die Zwecke dieses Abkommens:\nBegriffe.',
    'Es gelten:\n  - – für die Schweizerische Eidgenossenschaft: die PTT-Betriebe.',
    'Für den Vollzug: der Bundesrat.',
    'Für die Schweiz: gelten besondere Bestimmungen.',
    'Für den Schweizerischen Bundesrat gilt dieser Anhang.',
    'Zuständig sind:\nFür die Schweiz: das Bundesamt;\nfür die Vertragspartei: die Behörde.',
])
def test_operative_lists_not_signatures(body):
    rows = parse(body)
    assert rows[1][2] == body
    assert all(k != 'signature' for k, _, _ in rows)


# Recheck the ten independently located treaty boundaries against the held
# bytes. No party names or source contents are copied into the fixtures.
@pytest.mark.parametrize('path, digest, end', [
    ('0.512.169.11/art-021.md', '4bc1bc570fb1d964cf9e53473679b2a3f2c18723a4564171e13db3465ff2ab88', 805),
    ('0.631.252.913.693.92/art-004.md', '81ef9ee069d86edeab5efb0586c1117714af9aeb178f07c8c92b30a8af771ba3', 315),
    ('0.631.252.913.696.1/art-005.md', 'a50b0dd449c5b70d2787b81650bf194a1800a859998f577ced8f720477fc0a3d', 315),
    ('0.975.238.9/art-011.md', '1d66433ed5ddd7c82767c77d8123999fee9aabc8424320a748886837c752ca9d', 670),
    ('0.975.254.1/art-010.md', '997d907def6ef87b41560cf3c1ce923d1b95f9252149882bd11507bf027ce228', 723),
    ('0.975.276.0/art-012.md', '658bdbd14809d6574a4041d1ff70f52a8c1e8ca2ff8e734bc5c7e88c896c5393', 899),
    ('0.975.278.9/art-012.md', '58ed5e3ef1fb2a7354e739efb108e91871b7c9d1a913a3a9d7fbcf7765b75d40', 679),
    ('0.631.256.934.95/art-005.md', '314c3bfab989c3b8e802c801f2ad0dddc7f444980f0ca8bf5e22cdaf7cf6cb37', 148),
    ('0.973.248.71/art-011.md', '3ae8b3cbb97d87138d8541774f69bb2288b7e0ee816688b608514d041b939ebd', 1654),
    ('eli-2026-157/art-011.md', '1deee7593819a41b3f19665f12bf7434787b4a97e108c3479abf8c09dcb36ae1', 563),
])
def test_held_treaty_boundaries(path, digest, end):
    import hashlib
    import os
    from pathlib import Path

    root = Path(os.getenv('GLC_B1_CORPORA', '/data/lint/corpora')) / 'switzerland-law'
    src = root / path
    if not src.exists():  # layout of 17 Dec 2026: <act>/ under landesrecht/<d>/ or internationales-recht/<0.d>/;
        act, _, rest = path.partition('/')  # an ELI-named act sits in its SR group (STRUCTURE.md)
        found = sorted(root.glob('landesrecht/*/' + act)) + sorted(root.glob('internationales-recht/*/' + act))
        if found:
            src = found[0] / rest
    if any((d / 'SEALED.md').exists() for d in reversed(src.parents)) or not src.exists():
        pytest.skip('pinned holding unavailable')
    data = src.read_bytes()
    assert hashlib.sha256(data).hexdigest() == digest
    out = {}
    adapter.emit(out, 'CH', path, data, keys, 'test', path.split('/')[0])
    root, article, title, sign = out['node']
    assert sign['kind'] == 'signature'
    assert article['parent_key'] == sign['parent_key'] == root['node_key']
    assert article['segments'][0][2] == end == sign['segments'][0][1]
    assert sign['segments'][0][2] == len(data)


@pytest.mark.parametrize('line', [
    'Geschehen in Bern im Jahre 2020 ist kein Grund für einen Aufschub.',
    'Unterzeichnet in der Fassung von 2021 ist nur die Anlage.',
    'Geschehen zu Basel ist dies bereits früher.',
])
def test_place_or_year_is_not_a_dateline(line):
    body = 'Erste Zeile.\n\n' + line
    assert parse(body)[1][2] == body


@pytest.mark.parametrize('formula', ['verordnet:', 'beschliesst:', 'arrête:', 'ordina:'])
def test_final_enacting_words_in_preamble(formula):
    body = '# Präambel\n\nDer Bundesrat,\n\ngestützt auf Artikel 2,\n\n' + formula + '\n'
    out = {}
    data = body.encode()
    adapter.emit(out, 'CH', '0.123/praeambel.md', data, keys, 'test', '0.123')
    root, prov, head, enact = out['node']
    assert prov['kind'] == 'provision' and head['parent_key'] == prov['node_key']
    assert enact['kind'] == 'enacting_words' and enact['parent_key'] == root['node_key']
    start = data.index(formula.encode())
    assert prov['segments'][0][2] == start == enact['segments'][0][1]
    assert enact['segments'][0][2] == len(data)


def test_no_formula_in_normal_article():
    assert len(parse('Die zuständige Behörde\n\nverordnet:')) == 3


def test_inner_sections_keep_one_provision_and_detached_signature():
    body = ('## Abschnitt 1: Verfahren\n\nDie Bank gewährt Darlehen.\n\n'
            '## Abschnitt 2: Übertragung\n\nDie Regel gilt.\n\nGegeben zu Bern, am 20. Mai 1976.')
    rows = parse(body)
    assert [s for k, _, s in rows if k == 'heading'] == [
        '# Art. 11 Schlussbestimmungen', '## Abschnitt 1: Verfahren', '## Abschnitt 2: Übertragung']
    assert [s for k, _, s in rows if k == 'provision' and s] == ['Die Bank gewährt Darlehen.', 'Die Regel gilt.']
    assert len({par for k, par, _ in rows if k == 'heading'}) == 1
    assert rows[-1][0] == 'signature' and rows[-1][1] == rows[1][1]
