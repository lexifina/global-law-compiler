"""Printed addresses and their scopes, without changing the source projection."""
import pathlib
import sys
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'compiler' / 'frontends'))
from p6courts import adapter, idkeys


def tree(court, text):
    out = {}
    rec = dict(court_id=court, key='sample', path='example', holding='sample', licence='test',
               authority='test', decision_type='judgment')
    adapter.emit(out, idkeys, 'test', rec, text.encode())
    data = out['_blobs'][out['text'][0]['text_sha256']]
    rows = out['node']
    parents = {v['parent_key'] for v in rows}
    end = 0
    for a, b in sorted((s[1], s[2]) for v in rows if v['node_key'] not in parents for s in v['segments']):
        assert end <= a and not data[end:a].strip()
        end = b
    assert not data[end:].strip()
    return rows, data


DE = 'BUNDESVERWALTUNGSGERICHT\n\nBESCHLUSS\n\nIn dem Verfahren\n\nDie Beschwerde wird zurückgewiesen.\n\nGründe:\n\n'


def test_margin_across_divisions():
    rows, _ = tree('de-bverwg', DE + 'I.\n\n1 Die Sache.\n\n2 Es folgt.\n\nII.\n\n3 Die Gründe.\n\n4 Fortsetzung.')
    labeled = [n for n in rows if n.get('label_raw')]
    assert [n['label_raw'] for n in labeled] == ['I.', '1', '2', 'II.', '3', '4']
    assert all(n['label_source'] == 'text' for n in labeled)
    for div, a, b in (labeled[:3], labeled[3:]):
        assert div['kind'] == 'division' and a['parent_key'] == b['parent_key'] == div['node_key']
        assert [n['kind'] for n in rows if n['parent_key'] == div['node_key']] == ['heading', 'paragraph', 'paragraph']


def test_not_a_margin_sequence():
    for tail in ['1 Geld.\n\n2 Satz.\n\n2004 berichtet.', '1. Eins.\n\n2. Zwei.\n\n3. Drei.',
                 'I\n\nDas Gericht hat aus diesen Gründe\nn entschieden.\n\nVgl. II.']:
        rows, _ = tree('de-bverwg', DE + tail)
        assert not any(n.get('label_raw') for n in rows)


def test_xml_numbers_and_notes():
    rows, data = tree('nl-hr', '<uitspraak><section role="overwegingen"><title><nr>2</nr>Het geding</title>'
                      '<paragroup><nr>2.1</nr><para>De zaak.</para></paragroup>'
                      '<title><nr>3.</nr>Beoordeling</title><paragroup><nr>3.1</nr>'
                      '<parablock><para>De klacht.</para></parablock></paragroup></section>'
                      '<section role="beslissing"><title><nr>4</nr>Beslissing</title></section>'
                      '<footnotes><footnote>Bijlage.</footnote></footnotes></uitspraak>')
    assert data == b'2Het geding\n\n2.1\n\nDe zaak.\n\n3.Beoordeling\n\n3.1\n\nDe klacht.\n\n4Beslissing\n\nBijlage.'
    labeled = [n for n in rows if n.get('label_raw')]
    assert [(n['kind'], n['label_raw']) for n in labeled] == [
        ('heading', '2'), ('paragraph', '2.1'), ('heading', '3.'), ('paragraph', '3.1'), ('heading', '4')]
    assert all(n['label_source'] == 'publisher_markup' for n in labeled)
    assert data[slice(*labeled[1]['segments'][0][1:3])] == b'2.1\n\nDe zaak.'
    assert rows[-1]['kind'] == 'note' and rows[-1]['parent_key'] == rows[0]['node_key']


def test_older_numbered_heading_not_runin():
    rows, _ = tree('nl-hr', '<uitspraak><para>1. Het geding in cassatie</para><para>2. Beslissing volgt later.</para>'
                   '<para>3. Geding in cassatie</para><para>4. Beslissing</para></uitspraak>')
    assert [(n['kind'], n['label_raw']) for n in rows if n.get('label_raw')] == [
        ('heading', '1.'), ('heading', '3.'), ('heading', '4.')]


def test_untagged_section_outside_header():
    rows, _ = tree('nl-hr', '<uitspraak><uitspraak.info><para>Arrest</para></uitspraak.info>'
                   '<section><title><nr>2</nr>Uitgangspunten in cassatie</title>'
                   '<paragroup><nr>2.1</nr><para>Het Hof heeft beslist.</para></paragroup></section>'
                   '<section><title><nr>3</nr>Proceskosten</title><para>Geen.</para></section>'
                   '<section role="beslissing"><title><nr>4</nr>Beslissing</title></section></uitspraak>')
    parents = {n['node_key']: n['kind'] for n in rows}
    assert [(n['kind'], parents[n['parent_key']]) for n in rows if n.get('label_raw')] == [
        ('heading', 'facts'), ('paragraph', 'facts'), ('heading', 'reasoning'), ('heading', 'operative_part')]


def test_older_numbered_captions_and_dotted_numbers():
    rows, _ = tree('nl-hr', '<uitspraak><para>1. De bestreden uitspraak</para>'
                   '<para>2. Beoordeling van het derde middel</para><para>2.1. De klacht faalt.</para>'
                   '<para>2. De naasten, bedoeld in lid 1 onder b, zijn:</para><para>3. Slotsom.</para>'
                   '<para>4. Proceskosten</para><para>5. Beslissing.</para></uitspraak>')
    assert [(n['kind'], n['label_raw']) for n in rows if n.get('label_raw')] == [
        ('heading', '1.'), ('heading', '2.'), ('paragraph', '2.1.'), ('heading', '3.'),
        ('heading', '4.'), ('heading', '5.')]


def test_older_joined_caption():
    rows, b = tree('nl-hr', '<uitspraak><para>1. Geding in cassatie Belanghebbende heeft beroep ingesteld.</para>'
                   '<para>2. Beoordeling van de middelen 2.1. In cassatie staat vast.</para>'
                   '<para>3. Beslissing De Hoge Raad: verwerpt het beroep.</para></uitspraak>')
    assert [b[s:e] for n in rows if n['kind'] == 'heading' for _, s, e, _ in n['segments']] == [
        b'1. Geding in cassatie', b'2. Beoordeling van de middelen', b'3. Beslissing']
    assert [n['label_raw'] for n in rows if n.get('label_raw')] == ['1.', '2.', '2.1.', '3.']


def test_legacy_title_with_internal_dots_and_explicit_subnumber():
    rows, _ = tree('nl-hr', '<uitspraak><para>3. Beoordeling van het namens eiser B.V. voorgestelde middel</para>'
                   '<para>3.1. De klacht faalt.</para><para>4. Bewezenverklaring en bewijsvoering</para>'
                   '<paragroup><nr>4.1</nr><para>Het oordeel is juist.</para></paragroup></uitspraak>')
    parents = {n['node_key']: n['kind'] for n in rows}
    assert [(n['label_raw'], parents[n['parent_key']]) for n in rows if n.get('label_raw')] == [
        ('3.', 'reasoning'), ('3.1.', 'reasoning'), ('4.', 'reasoning'), ('4.1', 'reasoning')]


@pytest.mark.parametrize('initial', ['12 januari 1988', 'Nr. 41.502', 'No 30108', '1. APR. 1955'])
def test_header_date_is_not_a_heading(initial):
    rows, _ = tree('nl-hr', f'<uitspraak><para>{initial}</para><para>Arrest</para>'
                   '<para>1. Geding in cassatie</para></uitspraak>')
    assert [n.get('label_raw') for n in rows if n['kind'] == 'heading'] == ['1.']


def test_number_inside_title_without_nr():
    rows, _ = tree('nl-hr', '<uitspraak><section><title>1.Procesverloop in cassatie</title>'
                   '<title>2. Beoordeling van het eerste middel</title></section></uitspraak>')
    assert [(n.get('label_raw'), n.get('label_source')) for n in rows if n['kind'] == 'heading'] == [
        ('1.', 'text'), ('2.', 'text')]


@pytest.mark.parametrize('body', [
    '<parablock><para><emphasis role="bold">2. Beoordeling van het beroep</emphasis></para>'
    '<para>Het betoog faalt.</para></parablock>',
    '<para>2. Beoordeling van het beroep</para><para>Het betoog faalt.</para>',
])
def test_mixed_publisher_titles_and_caption_paragraphs(body):
    rows, data = tree('nl-hr', '<uitspraak><section role="procesverloop"><title><nr>1</nr>Procesverloop</title>'
                      + body + '</section><section role="beslissing"><title><nr>3</nr>Beslissing</title>'
                      '<para>Het beroep wordt verworpen.</para></section></uitspraak>')
    assert data.startswith(b'1Procesverloop\n\n2. Beoordeling van het beroep\n\nHet betoog faalt.\n\n3Beslissing')
    parents = {n['node_key']: n['kind'] for n in rows}
    assert [(n.get('label_raw'), parents[n['parent_key']]) for n in rows if n['kind'] == 'heading'] == [
        ('1', 'facts'), ('2.', 'reasoning'), ('3', 'operative_part')]
    para = next(n for n in rows if n['kind'] == 'paragraph')
    assert parents[para['parent_key']] == 'reasoning'


def test_numbered_emphasis_not_quoted_clauses():
    rows, _ = tree('nl-hr', '<uitspraak><section><title><nr>1</nr>Geding</title><paragroup>'
                   '<para><emphasis role="underline">2. Benoeming</emphasis> bezwaarde</para>'
                   '<para><emphasis role="bold">2. De combinatie is niet logisch.</emphasis></para>'
                   '<para><emphasis role="bold">2 De prejudiciële vragen</emphasis></para>'
                   '<para>2.1 De rechtbank vraagt.</para></paragroup></section></uitspraak>')
    assert [(n['kind'], n['label_raw']) for n in rows if n.get('label_raw')] == [
        ('heading', '1'), ('heading', '2'), ('paragraph', '2.1')]


@pytest.mark.parametrize('caption', ['Bijlage', 'Bijlage I'])
@pytest.mark.parametrize('nested', [True, False])
def test_disposition_ends_at_appended_text(caption, nested):
    closing = ('<section role="beslissing"><title>Beslissing</title><para>Het beroep faalt.</para>'
               '<para>Dit arrest is gewezen door de voorzitter.</para>')
    appendix = (f'<parablock><para><emphasis role="bold">{caption}</emphasis></para>'
                '<para>Artikel 3</para><para>Toelichting</para></parablock>')
    text = closing + (appendix + '</section>' if nested else '</section>' + appendix)
    rows, data = tree('nl-hr', '<uitspraak>' + text + '</uitspraak>')
    assert data.endswith((caption + '\n\nArtikel 3\n\nToelichting').encode())
    parent = {n['node_key']: n['kind'] for n in rows}
    assert [(n['kind'], parent[n['parent_key']]) for n in rows if n['kind'] in {'paragraph', 'heading', 'signature'}] == [
        ('heading', 'operative_part'), ('paragraph', 'operative_part'), ('signature', 'operative_part'),
        ('heading', 'decision'), ('paragraph', 'decision'), ('paragraph', 'decision')]


def test_annex_references_do_not_end_section():
    rows, _ = tree('nl-hr', '<uitspraak><section role="overwegingen"><para>Het hof citeert een stuk.</para><para>Bijlage I</para></section>'
                   '<section role="beslissing"><title>Beslissing</title><para>Zie de bijlage.</para>'
                   '<para>Bijlage bij de overeenkomst</para></section></uitspraak>')
    assert len([n for n in rows if n['kind'] == 'heading']) == 1


def test_annex_notice_before_actual_caption():
    rows, _ = tree('nl-hr', '<uitspraak><section role="beslissing"><title>Beslissing</title>'
                   '<para>Dit arrest is gewezen door de voorzitter.</para>'
                   '<para>Bijlage: tekst artikel 36.</para><para>Bijlage</para>'
                   '<para>1. Artikel 36</para></section></uitspraak>')
    parent = {n['node_key']: n['kind'] for n in rows}
    assert [(n['kind'], parent[n['parent_key']]) for n in rows[-3:]] == [
        ('note', 'decision'), ('heading', 'decision'), ('paragraph', 'decision')]


@pytest.mark.parametrize('title', ['Et sur le second moyen :', 'Mais sur le moyen, pris en sa quatrième branche',
                                   'MOYEN UNIQUE DE CASSATION', 'DEUXIEME MOYEN DE CASSATION :',
                                   'Second moyen de cassation (subsidiaire)', 'Sur sa recevabilité :',
                                   'Bien-fondé du moyen', 'Troisième moyen de cassation, subsidiaire',
                                   'Sur le moyen unique du pourvoi incident de M. X... :', 'Jonction'])
def test_fr_standalone_ground(title):
    text = 'Examen du moyen\nAttendu que le texte est clair,\n' + title + '\nLa partie demande la cassation.'
    rows, data = tree('fr-cass', text)
    assert any(n['kind'] == 'heading' and data[slice(*n['segments'][0][1:3])] == title.encode() for n in rows)


def test_fr_numbered_judgment_including_procedural_preface():
    text = ('LA COUR DE CASSATION\n\nDésistement partiel\n1. Il est donné acte.\n'
            'Faits et procédure\n2. Le litige.\nExamen des moyens\n3. Le moyen invoque :\n'
            '1. ALORS QUE le délai expire ;\n2. ALORS QUE la date manque.\nRéponse de la Cour\n'
            '4. La réponse.\n5 Selon les textes.\n6. Le résultat.')
    rows, _ = tree('fr-cass', text)
    labeled = [n for n in rows if n.get('label_raw')]
    assert [n['label_raw'] for n in labeled] == ['1.', '2.', '3.', '4.', '5', '6.']
    assert all(n['kind'] == 'paragraph' and n['label_source'] == 'text' for n in labeled)


def test_fr_pleading_not_judgment_series():
    text = ('Examen du moyen\n\nSur le moyen de cassation pris de la violation du code ;\n'
            '1. ALORS QUE la demande est tardive ;\n2. ALORS QUE la loi est claire ;\n'
            '3. ALORS QUE le délai expire.\nEt sur le moyen : la partie invoque une autre loi.')
    rows, data = tree('fr-cass', text)
    assert not any(n.get('label_raw') for n in rows)
    # V35 C2 (18 Dec 2026): the ground caption on its own line ending ";" is a heading too
    assert [data[slice(*n['segments'][0][1:3])] for n in rows if n['kind'] == 'heading'] == [
        b'Examen du moyen', 'Sur le moyen de cassation pris de la violation du code ;'.encode()]


def test_de_margins_survive_section_change_and_restart():
    rows, _ = tree('de-bverwg', '## Tenor\n\nAbgelehnt.\n\n## Tatbestand\n\n1 Der Antrag.\n\n'
                   '2 Der Streit.\n\n## Entscheidungsgründe\n\n3 Die Sache.\n\n4 Folge.\n\n'
                   '## Sonstiger Langtext\n\nG r ü n d e :\n\n1 Die Berichtigung.')
    assert [n['label_raw'] for n in rows if n.get('label_raw')] == ['1', '2', '3', '4', '1']
    assert sum(n['kind'] == 'heading' for n in rows) >= 5


@pytest.mark.parametrize('text', ['Gründe\n\n1 Die Sache.\n\n2 Der Beschluss.',
                                  '## Gründe\n\n1 Die Sache.\n\n2 Der Beschluss.',
                                  DE + '1   Die Sache.\n\n2   Der Beschluss.'])
def test_short_printed_de_series(text):
    rows, _ = tree('de-bverwg', text)
    assert [n.get('label_raw') for n in rows if n['kind'] == 'paragraph' and n.get('label_raw')] == ['1', '2']


def test_de_margins_at_soft_boundary_and_around_page():
    rows, _ = tree('de-bverwg', DE + '1   Die Sache.\n2   Der Streit.\n\n3\n\nSeite 2 von 4\n\nb) Kosten.\n\n4   Ende.')
    marked = [n for n in rows if n.get('label_raw')]
    assert [n['label_raw'] for n in marked] == ['1', '2', '3', '4']
    assert len(marked[2]['segments']) == 2
    assert sum(n['kind'] == 'furniture' for n in rows) == 1


@pytest.mark.parametrize('caption', ['Rechtsmittelbelehrung', 'Rechtsbehelfsbelehrung', 'Stichworte:', 'Gründe:'])
def test_procedure_and_keyword_captions(caption):
    rows, data = tree('de-bverwg', DE + 'Es folgt.\n\n' + caption + '\n\nText.')
    a = data.rindex(caption.encode())
    assert any(n['kind'] == 'heading' and n['segments'][0][1] == a for n in rows)


def test_not_de_short_number_in_body():
    rows, _ = tree('de-bverwg', DE + 'Spalte Nr.\n1 folgt.\n\nZiffer\n2 kommt noch.\n\nRechtsmittelbelehrung ist möglich.')
    assert not any(n.get('label_raw') for n in rows)


def test_new_de_order_and_editorial_caption():
    rows, _ = tree('de-bverwg', DE + '1   Entscheidung.\n\n2   Gründe.\n\nBeschluss\n\n'
                   '1   Der Wert.\n\nRechtsquellen:\n\nGG\n\nLeitsätze:\n\n1. Satz.')
    assert [n['label_raw'] for n in rows if n.get('label_raw')] == ['1', '2', '1']
    assert sum(n['kind'] == 'heading' for n in rows) >= 4
