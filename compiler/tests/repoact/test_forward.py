"""Publication displays between provisions and after the last provision."""
import pytest

from compiler.frontends.repoact import passes
from .test_verify3_fdb1c89 import _lay, _owner


@pytest.mark.parametrize('display,steps', [
    ('CAPÍTULO II\n\nDAS FUNÇÕES, DOS PRINCÍPIOS E DAS DIRETRIZES', ['chap:ii']),
    ('TITULO PRELIMINAR. Disposiciones generales\n\nCAPÍTULO I. Objeto y naturaleza',
     ['title:preliminar', 'chap:i']),
    ('CAPÍTULO III. Tarifas, universalidad y gratuidad', ['chap:iii']),
    ('SECCION I\n\n\nDE LOS DEFENSORES PUBLICOS EN LO CIVIL', ['sect:i']),
])
def test_forward_display(display, steps):
    lines, cs = _lay('## Art. 1\n\nA.\n\n' + display + '\n\n## Art. 2\n\nB.\n\n## Art. 3\n\nC.\n')
    assert _owner(lines, cs, display.splitlines()[0]) == []  # heading gap
    assert [c['context'] for c in cs if c['path'][0].startswith('art:')] == [[], steps, steps]


@pytest.mark.parametrize('display,step', [
    ('PART 2 – OFFENCES', 'part:2'),
    ('PART II.\n\nWATAN PROPERTY AND PROFITS THEREOF.', 'part:ii'),
    ('PART VIII\n     OFFICIATING WATANDARS AND DEPUTIES', 'part:viii'),
])
def test_forward_part(display, step):
    lines = ('1 Title\nThis Act applies.\n' + display + '\n2 Application\n').splitlines()
    cs = [dict(a=a, b=b, context=[], path=['sec:' + n])
          for n, a, b in [('1', 0, len(lines) - 1), ('2', len(lines) - 1, len(lines))]]
    out = passes.run(lines, cs, 0)
    assert out[0]['b'] == 2 and out[1]['context'] == [step]


@pytest.mark.parametrize('text', ['CAPÍTULO II de la ley.', 'CAPÍTULO III. Título\n\nOtro texto.',
                                 '“A.\n\nCAPÍTULO II\n\nNORMAS'])
def test_incidental_reference_not_display(text):
    lines, cs = _lay('## Art. 1\n\nA.\n\n' + text + '\n\n## Art. 2\n\nB.\n\n## Art. 3\n\nC.\n')
    assert _owner(lines, cs, 'CAPÍTULO')[0] == ('provision', ['art:1'])


@pytest.mark.parametrize('text', ['GEÇİCİ MADDE 1 – A.', 'GEÇİCİ MADDE\n1 – A.'])
def test_madde_inline_provisional(text):
    lines, cs = _lay('MADDE 27 – A.\nKurul ve\nkomisyon üyeleri\n' + text + '\nMADDE 28 – B.\n')
    for prefix in ('Kurul', 'GEÇİCİ'):
        assert _owner(lines, cs, prefix) == [('provision', ['gec:1'])]


@pytest.mark.parametrize('text', ['GEÇİCİ MADDE 4-6 uyarınca', '“GEÇİCİ MADDE 1 – A.”',
                                  '“A.\nGEÇİCİ MADDE 2 – B.”'])
def test_provisional_refs(text):
    lines, cs = _lay('MADDE 1 – A.\n' + text + '\nMADDE 2 – B.\n')
    assert not any(c['path'][0].startswith('gec:') for c in cs)


def test_nj_session():
    lines, cs = _lay('A person shall comply.\n\nSource: L.1951 (1st SS), c.344; amended 1991,c.91,s.55.\n')
    assert _owner(lines, cs, 'Source:') == [('note', ['note:source'])]


def test_ok_attestation():
    lines, cs = _lay('The order takes effect.\n\nIN WITNESS WHEREOF, I have set my hand and caused the Great Seal '
                     'of the State of Oklahoma to be affixed.\n\nBY THE GOVERNOR OF THE STATE OF OKLAHOMA\n\nA. B.'
                     '\n\nATTEST:\n\nC. D.\n\nAssistant Secretary of State\n\n### Notes\n\nOkla. Admin. Code § 1:2012-1'
                     '\n\nAdded at 29 Ok Reg 337, eff 2-6-12\n')
    assert _owner(lines, cs, 'The order')[0][0] == 'provision'
    assert _owner(lines, cs, 'IN WITNESS')[0][0] == 'furniture'
    assert _owner(lines, cs, 'Added')[0][0] == 'note'


def test_published_chapter_repeat():
    lines, cs = _lay('## Art. 1\n\nA.\n\nCAPÍTULO V\n\nOBJETIVOS\n\n## Art. 2\n\nB.\n\n'
                     'CAPÍTULO V\n\nDAS RESPONSABILIDADES\n\n## Art. 3\n\nC.\n')
    assert cs[1]['context'] == cs[2]['context'] == ['chap:v']
    assert cs[2]['division_marks'] == [lines.index('CAPÍTULO V', cs[1]['a'])]


def test_division_heading_per_display_and_repeat():
    from .test_repoact import all_pass, bundle, rec
    data = ('## Art. 1\n\nA.\n\nTITULO PRELIMINAR. Disposiciones generales\n\nCAPÍTULO I. Objeto y naturaleza'
            '\n\n## Art. 2\n\nB.\n\nCAPÍTULO I. Disposiciones finales\n\n## Art. 3\n\nC.\n').encode()
    b, _ = bundle([(rec('display'), data)])
    all_pass(b)
    assert [data[s:e].decode() for n in b.rows('node') if n['kind'] == 'heading'
            for _, s, e, _ in n['segments']] == ['TITULO PRELIMINAR. Disposiciones generales',
                                                 'CAPÍTULO I. Objeto y naturaleza',
                                                 'CAPÍTULO I. Disposiciones finales']


_GRANT = ('ORDINANCE\nBe It Ordained by the City Council of the City of Chicago:\n'
          'SECTION 1. Permission and authority are hereby given and granted to the applicant.\n'
          'Authority herein given and granted for a period of five (5) years from and after Date of Passage.\n'
          'Alderman\nA. B. 3rd Ward\nPage 1\nDrawing.\n')


def test_single_section_grant():
    lines, cs = _lay(_GRANT)
    assert _owner(lines, cs, 'ORDINANCE')[0][0] == 'preamble'
    assert _owner(lines, cs, 'Authority') == [('provision', ['sec:1'])]
    assert _owner(lines, cs, 'Alderman')[0][0] == 'furniture'
    assert _owner(lines, cs, 'Drawing')[0][0] == 'unparsed'


def test_not_last_grant():
    lines, cs = _lay(_GRANT + 'SECTION 2. This ordinance shall take effect upon passage.\n')
    assert _owner(lines, cs, 'SECTION 2')[0][0] == 'provision'
