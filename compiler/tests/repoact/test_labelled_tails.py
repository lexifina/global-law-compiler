"""Material at the edge of an already labelled block."""
from .test_shared_boundaries import _nodes


def pieces(text, unit, lang):
    data, _ = _nodes(text, unit, lang=lang)
    return [(n['kind'], t.strip()) for n, t in data]


def test_de_title_pairs_and_annexes():
    text = ('# Satzung\n\n## § 1 Anfang\n\nFerien gemäß § 14\n\nTeil 2 Schule\n\n'
            'Kapitel 1 Leistungsnachweise\n\n## § 2 Schluss\n\nRegeln.\n\n'
            'Anlage 1 zur Satzung zur Errichtung\n\nTabelle\n\n'
            'Anlage 2 zur Satzung zur Errichtung\n\nBeleg\n')
    rows = pieces(text, 'l:de-muenchen', 'de')
    assert rows[-5:-3] == [('heading', 'Teil 2 Schule'), ('heading', 'Kapitel 1 Leistungsnachweise')]
    assert [k for k, _ in rows[-3:]] == ['provision', 'annex', 'annex']


def test_de_single_missing_section_between_neighbours():
    text = ('§ 1 Ausleihe\n(1) Text.\n(2) Regel.\n§ 2 Behandlung der Medien, Geräte und Gegenstände '
            'und aller anderen Dinge – Haftung durch die Beteiligten\n(1) Sicher.\n(2) Weiter.\n'
            '§ 3 Inkrafttreten\nMorgen.\n\nAnlage zu § 1 Gebührentabelle für die Benutzung\nPosten\n')
    rows = pieces(text, 'l:de', 'de')
    assert [k for k, _ in rows[-4:]] == ['provision'] * 3 + ['annex']
    assert rows[-3][1].startswith('§ 2 Behandlung')


def test_de_running_references_not_titles():
    text = ('# Satzung\n\n## § 1 Titel\n\nTeil 2 gilt entsprechend.\n\n## § 2 Ende\n\n'
            'Anlage 1 ist Bestandteil.\n')
    assert not any(k in ('heading', 'annex') for k, _ in pieces(text, 'l:de-muenchen', 'de')[1:])


def test_bh_chapter_plus_caption():
    text = ('مادة (1)\n\nالنص.\n\nالفصل الثاني عشر\n\nالواجبات والمحظورات\n\n'
            'مادة (2)\n\nالنص.\n')
    assert ('heading', 'الفصل الثاني عشر\n\nالواجبات والمحظورات') in pieces(text, 'n:bh', 'ar')


def test_bh_not_running_prose():
    text = 'مادة (1)\n\nالفصل الثاني من القانون\n\nالنص.\n\nمادة (2)\n\nالنص.\n'
    assert not any(k == 'heading' for k, _ in pieces(text, 'n:bh', 'ar'))


def test_nl_adoption_versus_instructions():
    text = ('Artikel 1. Bekendmaking\nBijlage 2 wordt bekendgemaakt via: het blad.\n'
            'Artikel 2. Slot\nInwerkingtreding.\nAldus vastgesteld door het algemeen bestuur op 1 mei\n'
            'de secretaris-directeur,\nde dijkgraaf,\nBijlage 1 Kaart\nBijlage 2 Toelichting\n'
            'Toelichting.\nTerinzagelegging en beroep\nBericht.\n')
    rows = pieces(text, 'l:nl-waterschap-rivierenland', 'nl')
    assert [k for k, _ in rows[-6:]] == ['provision'] * 2 + ['furniture', 'annex', 'annex', 'note']
    assert 'wordt bekendgemaakt' in rows[-6][1]


def test_br_execution_and_annex():
    for unit, tail in [('l:br-sao-paulo', 'PREFEITURA D0 MUNICÍPIO DE SÃO PAULO, aos 30 de agosto de 1994\nPrefeito\nANEXO ÚNICO'),
                       ('s:br-mt', 'Palácio Paiaguás, em Cuiabá, 27 de dezembro de 2010\nANEXO I - QUADRO')]:
        text = 'Art. 1º Corpo.\nArt. 2º Esta Lei entra em vigor.\n' + tail + '\nTabela\n'
        rows = pieces(text, unit, 'pt')
        assert [k for k, _ in rows[-4:]] == ['provision'] * 2 + ['furniture', 'annex']


def test_hu_other_gazette_section_after_attachment():
    text = ('# A miniszter 1/2021. (I. 1.) AB rendelete\nA következőket rendelem el:\n'
            '1. §\nTest.\n2. §\nEz a rendelet hatályba lép.\nAláíró s. k.,\nminiszter\n'
            '1. melléklet a 1/2021. (I. 1.) AB rendelethez\nTábla\n'
            'VIII. A Kúria határozatai\nA Kúria határozata\nAz ügy száma: 1\nRendelkező rész\n')
    rows = pieces(text, '2:hu-kozlony', 'hu')
    assert [k for k, _ in rows[-4:]] == ['provision', 'furniture', 'annex', 'unparsed']
    assert rows[-1][1].startswith('VIII.')


def test_bn_exact_contents_mirror_and_date():
    text = ('# Fees Regulations\nNo. S 30\n13th. JUNE, 2002\nFEES ACT\n(CHAPTER 1)\nREGULATIONS\n'
            'ARRANGEMENT OF REGULATIONS\nRegulation\n1.\nCitation.\n2.\nCosts.\nSCHEDULE\nFEES\n'
            'FEES ACT\n(CHAPTER 1)\nREGULATIONS\nIn exercise of the power conferred by section 1\n'
            'Citation.\n1.\nThese Regulations apply.\n13th. JUNE, 2002\nContinuation.\n'
            'Costs.\n2.\nCharges.\nSCHEDULE\nFEES\nPART I\n13th. JUNE, 2002\nTariff\nMade this 5th. day.\n')
    data, _ = _nodes(text, 'n:bn', lang='en')
    assert any(n['kind'] == 'note' and s.strip().startswith('ARRANGEMENT') and 'SCHEDULE' in s for n, s in data)
    prov = [(len(n['segments']), s.strip()) for n, s in data if n['kind'] == 'provision']
    assert prov == [(2, 'Citation.\n1.\nThese Regulations apply.'), (1, 'Costs.\n2.\nCharges.')]
    assert [s.strip() for n, s in data if n['kind'] == 'furniture'] == ['13th. JUNE, 2002'] * 2 + ['Made this 5th. day.']
    assert any(n['kind'] == 'annex' and len(n['segments']) == 2 for n, _ in data)
    # If the TOC and captions disagree do not project the series.
    bad, _ = _nodes(text.replace('Costs.', 'Other.', 1), 'n:bn', lang='en')
    assert not any(s.strip().startswith('Costs.') for n, s in bad if n['kind'] == 'provision')
