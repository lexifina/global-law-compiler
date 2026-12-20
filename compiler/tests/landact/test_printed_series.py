import pytest

from compiler.tests.landact.test_adapter import bundle, rec


def parts(cc, body):
    text = ('# Order\n\n' + body).encode()
    b, _ = bundle([(rec('order', 'l:' + cc + '-local'), text)])
    return [(n['kind'], n['ext']['path'][0], b''.join(text[a:z] for _, a, z, _ in n['segments']).decode())
            for n in b.rows('node') if n['kind'] in ('provision', 'annex')]


def test_bilingual_form():
    doc = 'Forma.\n\nGamybos licencijos\n1 priedas\nAnnex 1\nData\n\nGamybos licencijos\n2 priedas\nAnnex 2\nData'
    p = parts('lt', doc)
    assert [k for k, _, _ in p] == ['provision', 'annex', 'annex']
    assert p[1][2].startswith('Gamybos')


def test_numbered_by_laws():
    p = parts('sh', 'Citation\n\n## 1.      These By-Laws apply.\n\nDuties\n\n## 2.      Pay charges.\n\n'
                    'SCHEDULE\n\n## 1.     A charge.\n\n## 2.     Other charges.')
    assert [a for _, a, _ in p] == ['sec:1', 'sec:2', 'sch:1']
    assert 'Duties' not in p[0][2]
    assert p[-1][0] == 'annex'


@pytest.mark.parametrize('case', ['Único. Objeto.', 'único. Modificación del Decreto.'])
def test_operative_heading(case):
    p = parts('es', 'En virtud de la Ley,\n\nDISPONGO:\n\n## Artículo ' + case + '\nEl objeto es este.')
    assert [a for _, a, _ in p] == ['art:único']
    assert p[0][2].startswith('## Artículo')


def test_iceland_subscription():
    p = parts('is', 'SAMÞYKKT\n\n   1. gr.\nUm hús.\n  2. gr.\nGildir.\n\nÁkvæði til bráðabirgða.\n'
                    'Frestur.\n\nUmhverfisráðuneytinu, 29. nóvember 1999.\nF. h. r.\nUndirritun.')
    assert [x for _, x, _ in p] == ['art:1', 'art:2', 'trans:1']
    assert 'ráðuneytinu' not in p[-1][2]


@pytest.mark.parametrize('line', ['Fait a Bujumbura, leJ°/ 4- /2026', 'Fait 4 Bujumbura, le).-/.9:/2026'])
def test_ministerial_subscription(line):
    p = parts('bi', 'Article 1 : Objet.\n\nArticle 2 : La présente ordonnance entre en vigueur.\n\n' +
                    line + '\n\nLE MINISTRE DES FINANCES, DU BUDGET')
    assert 'vigueur' in p[-1][2] and 'Bujumbura' not in p[-1][2]


def test_unconfirmed_markers():
    for cc, body in [('bi', 'Fait a Bujumbura, le 2 / 3 /2026\nUne référence.'),
                     ('sh', '## 1.      A charge.\n## 3.      Further charge.'),
                     ('es', '## Artículo único. Citado.'), ('lt', 'Gamybos licencijos\n2 priedas\nAnnex 1')]:
        assert len(parts(cc, 'Opening.\n\n' + body)) == 1


def test_simple_final_provision_after_quoted_change():
    doc = ('En virtud de la Ley, dispongo:\n\n## Artículo único. Modificación.\n\n«Texto».\n\n'
           'Disposición final. Entrada en vigor\n\nEl presente decreto entrará en vigor.\n\n'
           'Santiago de Compostela, dos de marzo de dos mil veintitrés\n\nPresidente')
    p = parts('es', doc)
    assert len(p) == 2 and p[1][2].startswith('Disposición final.')
    assert 'Santiago' not in p[1][2]
