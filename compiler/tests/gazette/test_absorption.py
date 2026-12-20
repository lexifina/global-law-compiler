"""A new instruction, annex, signature or notice must close the preceding span."""
from compiler.tests.gazette.test_adapter import all_pass, bundle, rec


def rows(s):
    data = s.encode()
    b, _ = bundle([(rec('sample'), data)])
    all_pass(b)
    from compiler.frontends.gazette.adapter import as_text
    data = as_text(data)
    return [(n['kind'], data[n['segments'][0][1]:n['segments'][0][2]].decode())
            for n in b.rows('node') if n['kind'] not in ('instrument', 'division')]


LEAD = '# Correction\n\n## AGENCY:\n\nOffice.\n\n## ACTION:\n\nFinal rule.\n\nThe rules are amended:\n\n'
PART = '## PART 21—REGULATIONS\n\n'
AUTH = ('1. The authority citation for part 21 continues to read as follows:\n\n'
        '## Authority:\n\n42 U.S.C. 1.\n\n')
FILED = '[FR Doc. 02-1000 Filed 1-1-02; 8:45 am]'


def test_part_directions_and_appendix():
    d = '2. Appendix A of Part 21 is revised to read as follows:'
    appendix = '## Appendix A of Part 21'
    out = rows(LEAD + PART + AUTH + d + '\n\n' + appendix + '\n\n' + FILED + '\n')
    assert out[-5:] == [('heading', PART.strip()), ('provision', AUTH.strip()), ('provision', d),
                        ('annex', appendix), ('furniture', FILED)]


def test_part_series():
    text = ''.join(f'## PART {i}—[Removed]\n\n{i}. Part {i} is removed.\n\n' for i in range(1, 4))
    out = rows(LEAD + text + FILED)
    assert [s for k, s in out if k == 'provision'] == [f'{i}. Part {i} is removed.' for i in range(1, 4)]


def test_subpart_between_authority_and_direction_and_after_quote():
    headings = ['## Subpart II—First', '## Subpart T-Second']
    text = ''.join(f'{h}\n\n{i}. Section 21.{i} is revised to read as follows:\n\n'
                   f'**§ 21.{i}**\n\n**Status.**\n\n(c) [Reserved]\n\n' for i, h in enumerate(headings, 2))
    out = rows(LEAD + PART + AUTH + text + FILED)
    for h in headings:
        assert ('heading', h) in out
    assert ('provision', AUTH.strip()) in out
    assert not any('Subpart' in s for k, s in out if k in ('quote', 'provision'))


def test_spaced_annexes_under_empty_article_heading():
    body = '# Arrêté\n\n## TITRE III\n\n### Article 1\nEssai.\n\n### Article 2\nIl sera publié.\n\n'
    annexes = ['### Article\n\nA N N E X E ' + x + '\n\n### LISTE\n\nTexte.' for x in 'ABC']
    out = rows(body + '\n\n'.join(annexes))
    assert [s for k, s in out if k == 'annex'] == annexes
    assert [s for k, s in out if k == 'provision'][-1].endswith('publié.')


def test_secured_thai_countersignature_and_explanatory_note():
    text = '# ประกาศ\n\nมาตรา ๑ ข้อความ\nมาตรา ๒ ข้อความ\n'
    sig = 'ผู้รับสนองพระราชโองการ\nนายกรัฐมนตรี'
    page = 'หน้า ๔๐\nเล่ม ๑๓๔ ตอนที่ ๒๑ ก ราชกิจจานุเบกษา'
    note = 'หมายเหตุ :- เหตุผลในการประกาศ'
    out = rows(text + sig + '\n' + page + '\n' + note)
    assert out[-3:] == [('signature', sig), ('furniture', page), ('note', note)]


def test_adjacent_notices_on_shared_page():
    title = 'Bekanntmachung über den Geltungsbereich des Übereinkommens Nr. '
    header = ('# ' + title + '22\n\n- Fundstelle: BGBl. II\n\n## Text\n\n'
              'Text aus der Textschicht der PDF-Ausgabe, ungeprüft; zweispaltige Seiten erscheinen verschränkt.\n\n')
    def notice(num):
        return title.replace(' über', '\nüber') + str(num) + '\nVom 1. Juni 2000\nInhalt.'
    out = rows(header + notice(11) + '\n' + notice(22))
    assert [s for k, s in out if k == 'provision'] == [notice(22)]


def test_negative_citations():
    s = '# Arrêté\n\n## Article 1\nVoir A N N E X E A.\n\n## Article 2\nSubpart III is discussed here.'
    out = rows(s)
    assert not any(k == 'annex' or (k == 'heading' and 'Subpart' in t) for k, t in out)


def test_column_collision_keeps_address_not_foreign_body():
    header = ('# Gesetz\n\n- Fundstelle: BGBl. I\n\n## Text\n\n'
              'Text aus der Textschicht der PDF-Ausgabe, ungeprüft; zweispaltige Seiten erscheinen verschränkt.\n\n')
    body = 'Artikel 1\nBezeichnung:\nArtikel 2\nSatz.               Gesetz\nTitel.             §1\n§2\nArtikel3\nInkrafttreten'
    out = rows(header + body)
    assert ('provision', 'Artikel 2') in out
    assert ('note', 'Satz.               Gesetz\nTitel.             §1\n§2') in out
    assert ('provision', 'Artikel3\nInkrafttreten') in out


def test_subpart_heading_does_not_take_following_body():
    from compiler.frontends.gazette.adapter import direction_pieces
    text = b'1. Add as follows:\n\n## Subpart A-Title\n\nBody.'
    assert [text[a:b] for a, b in direction_pieces(text, (0, len(text)))] == [
        b'1. Add as follows:', b'## Subpart A-Title', b'Body.']
