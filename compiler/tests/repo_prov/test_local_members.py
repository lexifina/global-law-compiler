"""Local printed headings in provision repositories: shared cuts, file-scoped keys."""
import pytest

from compiler.frontends.repo_prov import embedded


def parts(unit, path, t, **kw):
    c = dict({'path': path, '_members': {}}, **kw)
    data = ('№\n' + t).encode()
    start = len('№\n'.encode())
    out = embedded.split_file(data, start, len(data), 'provision', c, unit=unit)
    if out:
        assert embedded._covers(data, start, len(data), out)
        for p in out:
            piece = data[p['s']:p['e']].decode()
            if p.get('label'):
                assert p['label'] in piece
    return out or []


TH = '## บทเฉพาะกาล\nมาตรา ๔๒ ภายในสามสิบวันนับแต่วันที่พระราชบัญญัตินี้ใช้บังคับ'
RS = 'I. ОСНОВНЕ ОДРЕДБЕ\nПредмет уређивања\n# Члан 1.\nОвим правилником се уређују пословне књиге.'
KG = 'Глава 3. Судно\n# Статья 14. Идентификация судна\n1. Каждое судно имеет номер.'
HU = '## Általános rendelkezések\n1.\u2005§ (1)[^1] E rendelet hatálya az állam területére terjed ki.'
CR = 'REFORMAS DE LA LEY\nDE EJECUCION\n1995, No. 7500\nARTICULO 1.- Reformas\nSe reforman los artículos 2 y 3.'
IT = 'Emana il seguente regolamento:\nArt. 1.\n1. Il regolamento entra in vigore oggi.'
ACT = ('N° 7475\nLA ASAMBLEA LEGISLATIVA\nDECRETA:\nARTICULO 1.- Aprobación\nSe aprueba la medida.\n'
       'ARTICULO 2.- Vigencia\nLa ley rige a partir de su publicación.')
RO = '# Text\nArticolul 1\nPrezenta metodologie se aplică.\nCapitolul II\nOrganizarea\nArticolul 2\nSe aplică următoarele reguli.'
TR = ('125 SAYILI GENELGE\nUSUL VE ESASLAR\nAmaç\nMADDE 1- Bu Genelge oy verme işlemlerini içerir.\n'
      'Kapsam\nMADDE 2- Seçmen aşağıdaki şekillerde oy verir.')


@pytest.mark.parametrize('cc,path,text,expected,lead', [
    ('rs', 'art:1', RS, 'Члан 1.', 'heading'), ('kg', 'art:14', KG, 'Статья 14.', 'heading'),
    ('hu', 'art:1', HU, '1.\u2005§', 'heading'), ('th', 'sec:42', TH, 'มาตรา ๔๒', 'heading'),
    ('cr', 'art:1', CR, 'ARTICULO 1.', 'heading'), ('it', 'art:1', IT, 'Art. 1.', 'preamble'),
])
def test_caption(cc, path, text, expected, lead):
    head, p = parts('n:' + cc, [path], text.replace('\n', '\r\n'))
    assert head['kind'] == lead
    assert p['kind'] == 'provision' and p['orig'] and p['label'] == expected
    if cc == 'kg':
        assert head['printed_division'] == 'Глава 3'


def test_chapter_precedes_printed_member():
    t = 'CAPITULO IV\nResponsabilidades de la Contraloría\nArtículo 11 º.- La norma será aplicable.'
    h, p = parts('n:cr', ['art:11'], t)
    assert h['printed_division'] == 'CAPITULO IV'
    assert p['label'] == 'Artículo 11 º' and p['orig']


def test_unoccupied_second():
    v = parts('n:cr', ['art:1'], ACT)
    assert [p['kind'] for p in v] == ['preamble', 'enacting_words', 'provision', 'provision']
    assert v[2]['orig'] and v[3]['path'] == ['art:2']
    held = parts('n:cr', ['art:1'], ACT, _members={'art:2': None})
    assert sum(p['kind'] == 'provision' for p in held) == 1


def test_edition_with_chapter():
    v = parts('n:ro', ['text'], RO, file='demo/text.md')
    assert [p['kind'] for p in v] == ['heading', 'provision', 'heading', 'provision']
    assert v[2]['printed_division'] == 'Capitolul II'
    assert [p['path'] for p in v if p['kind'] == 'provision'] == [['art:1'], ['art:2']]
    assert not parts('n:ro', ['text'], RO, file='demo/text.md', _members={'art:2': None})


def test_circular():
    v = parts('n:tr', ['karar'], TR, file='election/ysk/norm/2015/2015mves-genelge125/karar.md')
    assert [p.get('path') for p in v] == [None, ['art:1'], ['art:2']]
    assert not parts('n:tr', ['karar'], TR, file='ruling/karar.md')


@pytest.mark.parametrize('cc,address,t', [('rs', 'art:2', RS), ('kg', 'art:4', KG), ('th', 'sec:4', TH),
                                            ('hu', 'art:10', HU), ('th', 'art:42', TH)])
def test_no_transfer_to_other_member(cc, address, t):
    out = parts('n:' + cc, [address], t)
    assert not any(p.get('label') for p in out)


def test_thai_chapter_label_is_not_the_section():
    t = '## หมวด ๑\n' + TH
    h, p = parts('n:th', ['sec:42'], t, label_raw='หมวด ๑')
    assert h['kind'] == 'heading' and p['label'] == 'มาตรา ๔๒'
    assert not parts('n:th', ['sec:42'], t, label_raw='หมวด ๒')


def test_protocol_scope():
    p = ['protocollo:7', 'art:1']
    out = parts('n:it', p, IT, file='trattato/protocollo-7/art-001.md', _members={'art:1': None})
    assert out[1]['orig'] and out[1]['label'] == 'Art. 1.'
    assert not parts('n:it', p, IT, file='trattato/protocollo-9/art-001.md')


CODE = '(615 ILCS 45/1) (from Ch. 19, par. 37.11)\nSec. 1.\nThe canal is managed by the State and its agencies.'


def test_public_code_heading():
    kw = dict(file='code/ilcs-615-45/doc-0003-061500450k1.md')
    h, p = parts('s:us-il', ['doc:3-61500450k-1'], CODE, **kw)
    assert h['kind'] == 'heading' and p['orig'] and p['label'] == 'Sec. 1.'
    for t in [CODE.replace('45/1', '45/3'), CODE.replace('Sec. 1.', 'Sec. 3.')]:
        assert not parts('s:us-il', ['doc:3-61500450k-1'], t, **kw)
    assert not parts('s:us-il', ['doc:3-61500450k-2'], CODE, **kw)


TREATY = ('AL DOILEA PROTOCOL din 26 martie 1999   MONITORUL OFICIAL\n+\nCapitolul 1\n'
          'Articolul 1     Definiţii  În sensul prezentului protocol se aplică următoarele definiţii.\n'
          'Articolul 2     Relaţia cu Convenţia  Prezentul protocol completează Convenţia.\n'
          'Capitolul 2\nArticolul 3     Domeniul de aplicare  Se aplică în cazul conflictului armat.')


def test_treaty_export():
    def parse(t, **kw):
        return parts('n:ro', ['text'], t, file='tratat/1999/03-26-protocol/text.md', **kw)
    out = parse(TREATY)
    assert [p['path'][0] for p in out if p.get('path')] == ['art:1', 'art:2', 'art:3']
    assert [p['printed_division'] for p in out if p.get('printed_division')] == ['Capitolul 1', 'Capitolul 2']
    assert not parse(TREATY.replace('Articolul 2', 'Articolul 4'))
    assert not parse(TREATY, _members={'art:3': None})


HU_NUMBERED = ('## 2. Közös rendelkezések\n\n3.\u2005§ (1) E rendelet hatálya az állam területére terjed ki.')


def test_numbered_hungarian_heading_uses_file_address():
    out = parts('n:hu', ['art:3'], HU_NUMBERED, label_raw='2.', file='jog/3-paragrafus.md')
    assert [p['kind'] for p in out] == ['heading', 'provision']
    assert out[0]['role'] == 'division_heading' and out[0]['printed_division'] == '2.'
    assert out[1]['orig'] and out[1]['label'] == '3.\u2005§'
    assert out[1]['s'] == out[0]['e'] == len('№\n## 2. Közös rendelkezések\n\n'.encode())


@pytest.mark.parametrize('path,raw,filename,text', [
    ('art:2', '2.', '2-paragrafus.md', HU_NUMBERED),
    ('art:3', '1.', '3-paragrafus.md', HU_NUMBERED),
    ('art:3', '2.', '1-paragrafus.md', HU_NUMBERED),
    ('art:3', '2.', '3-paragrafus.md', HU_NUMBERED.replace('ek\n', 'ek:\n')),
])
def test_numbered_caption_needs_shared_cut_and_agreement(path, raw, filename, text):
    assert not parts('n:hu', [path], text, file='jog/' + filename, label_raw=raw)


@pytest.mark.parametrize('scope,dirname', [
    (['atto-aggiuntivo-al-contratto-del:29', 'dicembre:1973'],
     'atto-aggiuntivo-al-contratto-del-29-dicembre-1973'),
    (['accordo-tra-le-parti:di'], 'accordo-tra-le-parti-di-una-federazione'),
    (['convenzione-per:l', 'istituzione:di'], 'convenzione-per-l-istituzione-di-una-scuola'),
])
def test_attachment_first_article_keeps_scope(scope, dirname):
    path = scope + ['art:1']
    file = f'test/{dirname}/art-001.md'
    # The act itself already has art:1. No path may be promoted to act level.
    kw = dict(file=file, _members={'art:1': None})
    p = parts('n:it', path, IT, **kw)
    assert [x['kind'] for x in p] == ['preamble', 'provision']
    assert p[1]['orig'] and not p[1].get('path') and p[1]['label'] == 'Art. 1.'
    assert not parts('n:it', path, IT, file=f'test/{dirname}x/art-002.md')
    assert not parts('n:it', path, IT, file='test/accordo-di-terzi/art-001.md')
    assert not parts('n:it', path, IT.replace('Art. 1.', 'Art. 2.'), **kw)
    assert not parts('n:it', path, IT + '\nArt. 2.\nAltre disposizioni.', **kw)
    assert not parts('n:sm', path, IT, **kw)


INDEX = '- TITOLO I DISCIPLINA GENERALE (Art. 1.)\n- Capo II PRINCIPI (Art. 3.)'


def test_italian_file_arrangement():
    p = parts('n:it', ['struttura'], INDEX, file='test/struttura.md',
              _members={'art:1': None, 'art:3': b'Art. 3.'})
    assert [(x['kind'], x.get('role')) for x in p] == [('note', 'arrangement')]


@pytest.mark.parametrize('text', [INDEX + '\nArt. 4.\nLegge.', INDEX.replace('3.', '4.'),
                                  INDEX.replace('Capo II', 'Il presente articolo'),
                                  INDEX.splitlines()[0], INDEX.replace('- ', '')])
def test_only_all_listed_divisions(text):
    opts = dict(file='test/struttura.md', _members={'art:1': None, 'art:3': None})
    assert not parts('n:it', ['struttura'], text, **opts)
    assert not parts('n:it', ['struttura'], INDEX, **dict(opts, file='test/art-001.md'))
    assert not parts('n:it', ['art:1'], INDEX, **opts)
    assert not parts('n:sm', ['struttura'], INDEX, **opts)


FM = '''TWENTY-FOURTH CONGRESS OF THE FEDERATED STATES OF MICRONESIA
THIRD REGULAR SESSION, 2026 CONGRESSIONAL BILL NO. 24-103
A BILL FOR AN ACT
To amend the amounts in the appropriation for public projects in the States.
BE IT ENACTED BY THE CONGRESS OF THE FEDERATED STATES OF MICRONESIA:
1 Section 1. Section 3 of Public Law No. 20-68, as amended,
2 is further amended to read as follows:
3 “Section 3. The sum is appropriated for the projects.”
6 Section 2. Section 5 of Public Law No. 20-68 is amended.
1 Section 3. This act shall become law upon approval.'''
FM_FILE = 'public-laws/congress-24/public-law-24-103/whole-act.md'
DE = '''Vom 15. März 2023
Auf Grund
- des § 6 Nummer 3 des Gesetzes
verordnet das Ministerium für Arbeit und Soziales:
Abschnitt 1 Anerkennung von Betreuungsvereinen'''
DE_FILE = 'verordnung/000-eingang.md'


def test_public_law_printed_line_numbers_do_not_supply_the_section_key():
    out = parts('n:fm', ['text'], FM, file=FM_FILE)
    assert [p['kind'] for p in out] == ['preamble', 'enacting_words'] + ['provision'] * 3
    assert [p['path'] for p in out[2:]] == [['sec:1'], ['sec:2'], ['sec:3']]
    assert [p['label'] for p in out[2:]] == ['Section 1.', 'Section 2.', 'Section 3.']
    assert out[3]['s'] == ('№\n' + FM).encode().index(b'6 Section 2.')


@pytest.mark.parametrize('text,file,members', [
    (FM.replace('6 Section 2.', 'Section 2.'), FM_FILE, {}),
    (FM.replace('6 Section 2.', '6 Section 5.'), FM_FILE, {}),
    (FM.replace('6 Section 2.', '6 Section 2a.'), FM_FILE, {}),
    (FM.replace('This act shall', 'A contract shall'), FM_FILE, {}),
    (FM, FM_FILE.replace('congress-24', 'congress-23'), {}),
    (FM, FM_FILE, {'sec:3': None}),
])
def test_public_law_does_not_assign_uncertain_or_occupied_runs(text, file, members):
    assert not parts('n:fm', ['text'], text, file=file, _members=members)


def test_opening_member_with_trailing_division_before_first_paragraph():
    out = parts('s:de-nw', ['art:0'], DE, file=DE_FILE, _members={'par:1': None})
    assert [p['kind'] for p in out] == ['preamble', 'heading']
    assert out[1]['printed_division'] == 'Abschnitt 1'
    assert out[1]['role'] == 'division_heading'


def test_opening_member_requires_adjacent_legal_structure():
    assert not parts('s:de-nw', ['art:0'], DE, file=DE_FILE)
    assert not parts('s:de-nw', ['art:0'], DE + '\n§ 1 Inhalt', file=DE_FILE, _members={'par:1': None})
    assert not parts('s:de-nw', ['art:1'], DE, file=DE_FILE, _members={'par:1': None})


DE_LIST = ('# Inhaltsübersicht\n\nAbschnitt 1\nZuständigkeit,\nUnterrichtung in\nStrafsachen, Antragstellung\n'
           '| § 1 | Örtliche Zuständigkeit |\nAbschnitt 2\nUnterrichtungsverfahren\n| § 2 | Verfahren |')
RS_NOTE = ('О Б Р А З Л О Ж Е Њ Е\nI. УСТАВНИ ОСНОВ Уставни основ за доношење овог закона.\n'
           'II. РАЗЛОЗИ ЗА ДОНОШЕЊЕ ЗАКОНА Измене.\nIII. ОБЈАШЊЕЊЕ ПОЈЕДИНАЧНИХ РЕШЕЊА У ЗАКОНУ Чланом 1.\n'
           'VI. ПРЕГЛЕД ОДРЕДАБА ЗАКОНА\nЧлан 5.\nРанији текст.')


@pytest.mark.parametrize('unit,file,key,text,members,role', [
    ('n:de', 'bund/gesetze/example/inhaltsuebersicht.md', 'inhaltsuebersicht', DE_LIST,
     ['par:1', 'par:2'], 'arrangement'),
    ('n:rs', 'predlog/11/1234-12/obrazlozenje.md', 'obrazlozenje', RS_NOTE,
     ['art:1', 'art:2'], 'explanatory_note'),
])
def test_nonoperative_companion(unit, file, key, text, members, role):
    opts = dict(file=file, _members=dict.fromkeys(members))
    result = parts(unit, [key], text, **opts)
    assert [(p['kind'], p['role']) for p in result] == [('note', role)]
    assert not parts(unit, [key], text, file=file, _members={members[0]: None})
    assert not any(p.get('role') == role for p in parts(unit, ['art:1'], text, **opts))
    assert not parts(unit, [key], text, file='other/text.md', _members=opts['_members'])
    assert not parts(unit, [key], text.split('\n', 1)[1], **opts)


@pytest.mark.parametrize('extra', ['\n§ 3 Inkrafttreten', '\nDie Vorschrift gilt.', '\n| § 1 | Text |',
                                   '\nAbschnitt 3\nWeitere Regelungen', '\n| § 4 | Text |'])
def test_incomplete_or_mixed_contents(extra):
    assert not parts('n:de', ['inhaltsuebersicht'], DE_LIST + extra,
                     file='bund/gesetze/example/inhaltsuebersicht.md',
                     _members=dict.fromkeys(['par:1', 'par:2', 'par:3', 'par:4']))


LONG = ('Publicarea anunțurilor de participare la procedura de atribuire a contractului '
        'de concesiune de lucrări publice sau de concesiune de servicii')
CITED = 'Valorificarea lemnului obținut în condițiile art. 60 alin. (5) lit. g) din Legea nr. 46/2008'


def ro_text(heading, prior='Se aplică dispozițiile generale.', after='Articolul 2'):
    return f'# Text\nArticolul 1\n{prior}\n{heading}\n{after}\nProcedura se aplică astăzi.'


@pytest.mark.parametrize('mark,title,sub', [
    ('Capitolul IV', LONG, ''), ('Secțiunea a 6-a', CITED, ''),
    ('Capitolul II', LONG, 'Secțiunea 1\nOrganizarea licitațiilor'),
    ('Capitolul II', 'Valorificarea masei lemnoase', 'Secțiunea 1\n' + LONG),
])
def test_numbered_export_divisions(mark, title, sub):
    seams = [mark + '\n' + title] + ([sub] if sub else [])
    text = ro_text('\n'.join(seams)).replace('\n', '\r\n')
    data = ('№\n' + text).encode()
    v = parts('n:ro', ['text'], text, file='anexa/exemplu/text.md')
    assert [p['kind'] for p in v[1:]] == ['provision'] + ['heading']*len(seams) + ['provision']
    assert [p['path'] for p in (v[1], v[-1])] == [['art:1'], ['art:2']]
    for p, seam in zip(v[2:-1], seams, strict=True):
        assert p['printed_division'] == seam.splitlines()[0] and p['role'] == 'division_heading'
        assert data[p['s']:p['e']].decode().strip().splitlines() == seam.splitlines()


@pytest.mark.parametrize('text', [
    ro_text('Capitolul IV\n' + LONG + '.'), ro_text('Capitolul IV\n' + LONG + '. Alt text'),
    ro_text('Capitolul IV\n' + LONG + '\nSe aplică regula.'),
    ro_text('Capitolul IV\n' + LONG, prior='Lista este următoarea:'),
    ro_text('Capitolul IV\n' + LONG, prior='«Acestea se aplică.'),
    ro_text('Capitolul IV\n' + LONG, prior='Va avea următorul cuprins:\nO nouă regulă.'),
    ro_text('Capitolul IV\n' + LONG, after='Articolul 3'),
    ro_text('Capitolul IV\n' + LONG + '\nCapitolul V\nUn alt titlu'),
    ro_text('Secțiunea 1\n' + LONG + '\nCapitolul V\nUn alt titlu'),
    ro_text('Capitolul IV\n' + LONG + ' _____'), ro_text('Capitolul IV\n' + LONG + ' «text»'),
])
def test_numbered_export_keep_ambiguous(text):
    v = parts('n:ro', ['text'], text, file='anexa/exemplu/text.md')
    assert not any(p['kind'] == 'heading' and p.get('printed_division') for p in v)


def mixed_edition(seam):
    # A long adjacent caption makes the shared whole-file cut abstain.
    return ro_text('Capitolul I\n' + LONG) + '\n' + seam + '\nArticolul 3\nSe aplică regula.'


@pytest.mark.parametrize('mark,title', [
    ('Capitolul 2', 'Competentele de acordare a înlesnirilor la plata impozitelor'),
    ('Capitolul 14', LONG), ('Titlul II', 'Dispoziții generale'),
    ('Secțiunea a 2-a', 'Indicatoarele'), ('Capitolul III', 'Marcajele'),
])
def test_export_chapter_between_complete_articles(mark, title):
    seam = mark + '\n' + title
    text = mixed_edition(seam)
    data = ('№\n' + text).encode()
    v = parts('n:ro', ['text'], text, file='anexa/exemplu/text.md')
    assert [p['kind'] for p in v[3:]] == ['provision', 'heading', 'provision']
    assert [p['path'] for p in (v[1], v[3], v[-1])] == [['art:1'], ['art:2'], ['art:3']]
    assert v[4]['role'] == 'division_heading' and v[4]['printed_division'] == mark
    assert data[v[4]['s']:v[4]['e']].decode().strip() == seam


@pytest.mark.parametrize('seam', [
    'Capitolul 02\n' + LONG, 'Capitolul 0\n' + LONG, 'Capitolul 2\nAstfel',
    'Capitolul 2\nMarcajele.', 'Titlul II\nDispoziții generale\nCapitolul 2\nReguli speciale',
    'Capitolul 2\nMarcajele\nSe aplică legea.', 'Capitolul 2\n«Indicatoarele»',
])
def test_no_ambiguous_export_chapter(seam):
    v = parts('n:ro', ['text'], mixed_edition(seam), file='anexa/exemplu/text.md')
    assert [p['printed_division'] for p in v if p.get('printed_division')] == ['Capitolul I']


AGREEMENT = TREATY.replace('\n+', '\nPărţile la prezentul protocol au convenit următoarele:\n+')


@pytest.mark.parametrize('end', ['\n', '\r\n'])
def test_treaty_assent_before_first_chapter(end):
    t = AGREEMENT.replace('\n', end)
    out = parts('n:ro', ['text'], t, file='tratat/exemplu/text.md')
    assert [p['path'][0] for p in out if p.get('path')] == ['art:1', 'art:2', 'art:3']
    assert out[0]['kind'] == 'preamble'
    assert out[0]['e'] == out[1]['s'] == len(('№\n' + t.split('Capitolul')[0]).encode())


@pytest.mark.parametrize('text,kw', [
    (AGREEMENT.replace('au convenit', 'se introduc'), {}),
    (AGREEMENT.replace('Părţile', '«Părţile'), {}),
    (AGREEMENT.replace('Articolul 2', 'Articolul 4'), {}),
    (AGREEMENT.replace('completează Convenţia.', 'va avea următorul cuprins:'), {}),
    (AGREEMENT.replace('MONITORUL OFICIAL', 'NOTĂ'), {}),
    (AGREEMENT, {'_members': {'art:2': 1}}), (AGREEMENT, {'form': True}),
    (AGREEMENT, {'context': 'continuation'}), (AGREEMENT, {'reserved': True}),
])
def test_no_assent_cut_on_ambiguous_treaty(text, kw):
    assert not parts('n:ro', ['text'], text, file='tratat/exemplu/text.md', **kw)


COLLECTIVE = ('CONTRATTO COLLETTIVO NAZIONALE DI LAVORO DEL 3 GIUGNO 1959\n'
              "Il giorno 3 giugno 1959,\ntra\nl'ASSOCIAZIONE DELLE IMPRESE;\ne\n"
              'la FEDERAZIONE DEI LAVORATORI, col Segretario Generale Aggiunto, on.le A B:\n'
              'la FEDERAZIONE NAZIONALE DEGLI IMPIEGATI.\nArt. 1.\nCONTRATTO\n'
              'Il presente contratto consta di:\na) una parte generale;\nb) una parte speciale.')
CCNL = 'normativa/dpr/1959/1/allegati/ccnl-imprese/art-001.md'


def test_joint_office_not_instruction():
    pieces = parts('n:it', ['art:1'], COLLECTIVE, file=CCNL)
    assert [p['kind'] for p in pieces] == ['preamble', 'provision']
    assert pieces[-1]['orig'] and pieces[-1]['label'] == 'Art. 1.'
    assert pieces[-1]['s'] == len(('№\n' + COLLECTIVE.partition('Art. 1.')[0]).encode())


@pytest.mark.parametrize('what, instead', [
    ('Segretario Generale Aggiunto', 'è aggiunto'), ('tra\n', 'segue\n'),
    ('IMPIEGATI.', 'IMPIEGATI:'), ('Art. 1.', '«Art. 1.'),
    ('IMPIEGATI.', 'IMPIEGATI.\nÈ aggiunto il seguente articolo:'),
    ('la FEDERAZIONE DEI', 'la seguente disposizione DEI'),
    ('speciale.', 'speciale.\nArt. 2.\nAltra norma.'),
])
def test_no_office_exception(what, instead):
    assert not parts('n:it', ['art:1'], COLLECTIVE.replace(what, instead), file=CCNL)


@pytest.mark.parametrize('kw', [dict(file='alt/art-001.md'), dict(file=CCNL, form=True),
                               dict(file=CCNL, context=['ann:1']), dict(file=CCNL, join=True)])
def test_only_standalone_collective(kw):
    assert not parts('n:it', ['art:1'], COLLECTIVE, **kw)
