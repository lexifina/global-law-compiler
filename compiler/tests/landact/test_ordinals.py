"""Source-specific body displays: refuse citations and discontinuous series."""
import pytest
from compiler.frontends.landact import series
from .test_adapter import all_pass, bundle, rec


def read(unit, body):
    text = ('---\ntitle: sample\n---\n\n' + body + '\n').encode()
    b, _ = bundle([(rec('a', unit=unit), text)])
    all_pass(b)
    from compiler.frontends.landact.adapter import as_text
    text = as_text(text)
    rows = []
    for n in b.rows('node'):
        _, a, z, *_ = n['segments'][0]
        rows.append((n['kind'], n.get('label_raw'), text[a:z].decode()))
        if n['kind'] == 'provision' and n.get('label_raw'):
            assert n['label_source'] == 'text'
    return rows


AR = ('ORDENANZA Nº 165\nEL CONCEJO, SANCIONA CON FUERZA DE:\nORDENANZA\n\n'
      '## Art. 1º\n) OTORGASE al área pública el pago de\n'
      'tres cuotas iguales.Art. 2°) FACÚLTASE al órgano.Art. 3º) La erogación se hará\n'
      'mediante un depósito.Art. 4º)\n\nREGISTRESE, comuníquese y archívese.')


def test_argentina_ordinance_has_glued_ordinal_displays():
    p = read('l:ar-ejemplo', AR)
    assert [(l, s) for k, l, s in p if k == 'provision'] == [
        ('Art. 1º', '## Art. 1º\n) OTORGASE al área pública el pago de\ntres cuotas iguales.'),
        ('Art. 2°', 'Art. 2°) FACÚLTASE al órgano.'),
        ('Art. 3º', 'Art. 3º) La erogación se hará\nmediante un depósito.'),
        ('Art. 4º', 'Art. 4º)\n\nREGISTRESE, comuníquese y archívese.')]
    assert any(k == 'enacting_words' and s.endswith('DE:\nORDENANZA') for k, l, s in p)


@pytest.mark.parametrize('bad', [AR.replace('SANCIONA', 'CITA'), AR.replace(' 3º', ' 4°'),
                                 AR.replace('FACÚLTASE', '«FACÚLTASE').replace('hará', 'hará»'),
                                 AR.replace('Art. 3º)', 'Art. 3º de la'), AR.split('REGISTRESE')[0]])
def test_no_guessed_ordinal_run(bad):
    assert not series.enacted(bad.splitlines(), 0, 'ar')


NG = ('DIRECTIVE 07/19\n\nLETTER TO ALL BANKS\n\nGUIDELINES FOR BANK RECORDS\n\n'
      '## Section 1\nFollowing the issuance of prior instructions, the following apply:\n'
      '1. Guidelines on retention\n2. Guidelines on filing')


def test_nigeria_only_marked_section_not_the_enumeration():
    p = read('2:ng-federal', NG)
    assert [(l, s) for k, l, s in p if k == 'provision'] == [('Section 1', NG[NG.index('##'):])]
    assert any(k == 'preamble' and s.endswith('RECORDS') for k, l, s in p)


@pytest.mark.parametrize('bad', [NG.replace('LETTER TO ALL BANKS', 'AMENDMENT'),
                                 NG.replace('Section 1', 'Section 1 of the Act'),
                                 NG + '\n## Section 2\nThe directive takes effect.'])
def test_no_detached_section_on_quote_or_second_display(bad):
    assert not series.enacted(bad.splitlines(), 0, 'ng')


IN = ('The Act to provide for education.\n    BE it enacted by Parliament as follows:—\n'
      '    CHAPTER I\n  PRELIMINARY\n   1. Short title and commencement.—(1) This Act may be called the Act.\n'
      '  2. Definitions.—In this Act certain words are defined in\nsection 19.\n'
      '1. 22nd January, 2015, vide order.\n\n 3. Powers.—The authority acts under sub-\nsection (1).\n'
      '4. Grants.—The authority may make grants.')


def test_section_caption_run_wins_over_wrapped_references():
    p = read('2:in-central', IN)
    assert [l for k, l, s in p if k == 'provision'] == ['1.', '2.', '3.', '4.']
    assert any(k == 'enacting_words' and s.startswith('BE it') for k, l, s in p)
    assert not any('CHAPTER' in s for k, l, s in p if k == 'provision')


@pytest.mark.parametrize('bad', [IN.replace('BE it enacted', 'Once enacted'), IN.replace('4. Grants', '5. Grants'),
                                 IN.replace(' 3. Powers', ' 3. powers'), IN.replace('In this', '“In this') + '”'])
def test_incomplete_or_quoted_run_declined(bad):
    assert not series.indian(bad.splitlines(), 0)


def test_paired_reversed_quotes_and_schedule_column_header_not_a_section():
    s = IN.replace('certain words', 'Group „A‟ staff') + '\n\nTHE SCHEDULE\nSI.   Name of the      Location\nNo.\n1.    Body             State'
    assert series.indian(s.splitlines(), 0)
    p = read('2:in-central', s)
    assert [l for k, l, s in p if k == 'provision'] == ['1.', '2.', '3.', '4.']
    assert not series.indian(s.replace('A‟', 'A').splitlines(), 0)
