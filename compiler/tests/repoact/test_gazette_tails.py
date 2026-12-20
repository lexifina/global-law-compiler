"""Official bulletins: publication metadata, decisions and execution blocks."""
from .test_shared_boundaries import _nodes


def test_omitted_or_deleted_addendum_range():
    rows, _ = _nodes('## 제1조(목적)\n본문.\n## 부 칙\n부 칙\n## 제1조(시행일)\n'
                     '이 조례는 공포한 날부터 시행한다.\n제2조 및 제3조 삭제\n',
                     's:kr-49', line_reading='ko', lang='ko')
    assert rows[-1][0]['kind'] == 'note' and rows[-1][1] == '제2조 및 제3조 삭제'


def test_budapest_decision():
    rows, _ = _nodes('Az Alkotmánybíróság 4/2011. (I. 28.) AB határozata\n'
                     'A MAGYAR KÖZTÁRSASÁG NEVÉBEN!\nhatározatot:\nDöntés.\n'
                     'Indokolás\nI. Indok.\nBudapest, 2011. január 25.\n'
                     'Dr. X. s. k.,\nalkotmánybíró\nAlkotmánybírósági ügyszám: 1/H/2010.',
                     '2:hu-kozlony', lang='hu')
    assert [n['kind'] for n, _ in rows] == ['preamble', 'provision', 'heading', 'provision', 'furniture', 'note']
    assert rows[2][1] == 'Indokolás' and rows[4][1].startswith('Budapest,')


def test_baghdad_instrument():
    rows, _ = _nodes('رئاسة الجمهورية\nنؤكد بهذه الوثيقة قرار جمهورية العراق بالانضمام.\n'
                     'وإقراراً بذلك، وقعنا على هذه الوثيقة.\nكتب في بغداد في اليوم\n'
                     'الموافق لليوم التاسع\nرئيس الجمهورية\nوزير الخارجية\n*نشر القانون رقم (6)',
                     'n:iq', lang='ar')
    assert [n['kind'] for n, _ in rows] == ['provision', 'furniture', 'note']
    assert rows[1][1].startswith('وإقراراً')


def test_lower_saxony_bulletin():
    rows, _ = _nodes('# Beispiel\n\n- Fundstelle: Nds. MBl. 2026 Nr. 1\n'
                     '- Ausgefertigt/erlassen: 2026-01-01\n- Art: Bekanntmachung\n---\n'
                     'Niedersächsisches\nMinisterialblatt\nHannover, den 3. Januar 2026\n'
                     'Nummer 1\nFinanzministerium\nBeispiel\nGemäß § 1 gilt dies.\n'
                     'Herausgeber: Niedersächsische Staatskanzlei', 's:de-laender', lang='de')
    assert [n['kind'] for n, _ in rows] == ['heading', 'note', 'furniture', 'heading', 'provision', 'furniture']
    assert rows[4][1] == 'Gemäß § 1 gilt dies.'


def test_wrapped_title_before_notice_citation():
    text = ('# Besoldung; Neufassung\n\n- Fundstelle: Nds. MBl. 2025 Nr. 292\n'
            '- Art: Bekanntmachung\n---\nNiedersächsisches\nMinisterialblatt\nNummer 292\n'
            'Finanzministerium\nBesoldung;\nNeufassung Bek. d. MF v. 05.06.2025\n'
            'Gemäß § 31 wird festgesetzt.\nHerausgeber: Staatskanzlei')
    for title, split in (('Besoldung; Neufassung', True), ('Besoldung', False)):
        rows, _ = _nodes(text.replace('Besoldung; Neufassung', title), 's:de-laender', lang='de')
        assert (rows[-1][0]['kind'] == 'furniture') == split
