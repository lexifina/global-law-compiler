"""Literal designations in enacted series and marked attachments."""
import pytest

from .test_shared_boundaries import _nodes


_ORDER = ('## Order concerning reports\n\nBy the authority vested in me as President,\n\n'
          'I hereby order:\n\nSection 1 . Amendments.\n\n“ Section 1 . (a) Body.”\n\n')
_END = 'THE WHITE HOUSE,\n\nJanuary 8, 2025.\n\n[FR Doc. 2025-00000]\n'


def test_presidential_order():
    rows, _ = _nodes(_ORDER + 'Sec. 2 . Reports.\n\n' + _END, '2:us-fr', lang='en')
    assert [(n['kind'], n.get('label_raw')) for n, s in rows] == [
        ('heading', None), ('preamble', None), ('provision', 'Section 1 .'),
        ('provision', 'Sec. 2 .'), ('furniture', None), ('note', None)]
    assert rows[2][1].endswith('Body.”')
    assert rows[4][1].endswith('2025.')


@pytest.mark.parametrize('rest', ['Section 1 . Again.', 'Sec. 3 . Gap.'])
def test_no_restarted_order(rest):
    rows, _ = _nodes(_ORDER + rest + '\n\n' + _END, '2:us-fr', lang='en')
    assert not [n for n, s in rows if n.get('label_raw') == 'Section 1 .']


def test_no_order_in_prose():
    rows, _ = _nodes(_ORDER.replace('I hereby order:', 'Excerpt:') + _END, '2:us-fr', lang='en')
    assert not [n for n, s in rows if n.get('label_raw') == 'Section 1 .']


def test_history_and_chapter():
    rows, _ = _nodes('(REFORMADO, P.O. 1 DE ENERO DE 2025)\nCAPÍTULO III\nDE LOS SERVICIOS\n'
                     '(REFORMADO, P.O. 1 DE ENERO DE 2025)\nArtículo 33\nTexto.', 's:mx-col', lang='es')
    assert [n.get('label_raw') for n, s in rows if n['kind'] == 'heading'] == ['CAPÍTULO III']


_RES = 'A Kormány 1000/2025. (I. 1.) Korm. határozata\na kifizetésről\n'
_RES_END = ('Aláírás s. k.,\nminiszterelnök\n\n1. melléklet az 1000/2025. (I. 1.) Korm. '
            'határozathoz\nI. sor\n2. melléklet az 1000/2025. (I. 1.) Korm. határozathoz\nII. sor')


@pytest.mark.parametrize('lead,body,labels', [
    ('A Kormány\n', '1. a Kvtv.\n1. melléklet LXXII. pont,\n2. Egészségügy\n'
     '5. pontjában írtak szerint;\n2. egyetért;\n5. prioritása van.\n', ['1.', '2.']),
    ('', '1. A rendelet\na) első feltétel;\nb) második feltétel.\n2. Ez a határozat.\n', ['1.', '2.']),
    ('A Kormány az ügyben\n', 'a) jóváhagyja;\nb) felhívja.\n', ['a)', 'b)']),
])
def test_resolution_before_budget_tables(lead, body, labels):
    rows, _ = _nodes(_RES + lead + body + _RES_END, '2:hu-kozlony', lang='hu')
    assert [n.get('label_raw') for n, s in rows if n['kind'] == 'provision'] == labels
    assert [n.get('label_raw') for n, s in rows if n['kind'] == 'annex'] == ['1. melléklet', '2. melléklet']
    assert any(n['kind'] == 'furniture' and s.endswith('miniszterelnök') for n, s in rows)
    assert rows[0][0]['kind'] == 'heading' and rows[0][1] == _RES.strip()


def test_resolution_gap_and_unrelated_attachments():
    rows, _ = _nodes(_RES + 'A Kormány\n1. a feltételek;\n3. elrendeli.\n'
                     + _RES_END.replace('1000/', '1001/'), '2:hu-kozlony', lang='hu')
    assert not any(n.get('label_raw') == '1. melléklet' for n, s in rows)
