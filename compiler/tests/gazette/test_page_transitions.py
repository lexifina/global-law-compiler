"""Reduced publication boundaries from R15 (draw, source UTF-8 byte)."""
import pytest

from compiler.tests.gazette.test_absorption import rows, LEAD, AUTH, PART, FILED
from compiler.tests.gazette.test_jorf_boundaries import PAIR


TH = 'หน้า ๒\nเล่ม ๑๒๕ ตอนที่ ๑๐๙ ก ราชกิจจานุเบกษา ๑๔ ตุลาคม ๒๕๕๑'


def test_running_pair_inside_article_without_title():  # 1531:3724
    # Verdict 2c7ab715 (18 Dec): a page break must not split the article into a labelled part and an
    # unlabelled continuation. The page pair is a furniture child of มาตรา ๔; the words after it are the
    # same provision's closing segment.
    from compiler.tests.gazette.test_adapter import all_pass, bundle, rec
    from compiler.frontends.gazette.adapter import as_text
    before = 'มาตรา ๔ จำนวน ๒๔๐ , ๙๔๐ , ๖๓๖ , ๙๐๐ บาท จำแนกดังนี้'
    after = '(๑) ข้อความ'
    s = before + '\n' + TH + '\n' + after + '\nมาตรา ๕ ข้อความ'
    out = rows(s)
    assert ('furniture', TH) in out
    b, _ = bundle([(rec('sample'), s.encode())])
    all_pass(b)
    nodes = list(b.rows('node'))
    data = as_text(s.encode())
    art4 = [n for n in nodes if n['kind'] == 'provision'
            and data[n['segments'][0][1]:n['segments'][0][2]].decode().startswith('มาตรา ๔')][0]
    assert any(data[g[1]:g[2]].decode().strip() == after for g in art4['segments'])
    assert any(n['kind'] == 'furniture' and n['parent_key'] == art4['node_key'] for n in nodes)
    assert not any(n['kind'] == 'provision' and data[n['segments'][0][1]:n['segments'][0][2]].decode().strip() == after
                   for n in nodes)
    assert all(k != 'furniture' for k, s in rows(before + ' ' + TH + '\n' + after))


def test_heading_before_page_break():  # 1535:354733
    h = 'ลักษณะ ๖\nบทกำหนดโทษเกี่ยวกับการขึ้นทะเบียนตำรับ'
    assert ('heading', h) in rows('มาตรา ๑๕๗ เนื้อหา\n' + h + '\n' + TH + '\nมาตรา ๑๕๘ ข้อความ')


@pytest.mark.parametrize('page,tail', [(9, '\f'), (1, '')])  # 1988:11243, 1997:2442
def test_terminal_folio(page, tail):
    assert ('furniture', str(page)) in rows('この規則は、令和９年４月１日から施行する。\n\n\n\n\n'
                                           + ' ' * 34 + str(page) + '\n' + tail)


def test_supplement():  # 1473:7818
    h = 'THE OFFICIAL GAZETTE [LEGAL Supplement] — B 16™ MAY, 2024\n\n1217'
    assert ('furniture', h) in rows('Instructions .................+5 186-59\n\n' + h + '\n\nPART 6 —- APPROVED')


@pytest.mark.parametrize('first,next_', [  # 381:5911, 637:4503
    ('A N N E X E I (*)\n\nZone de Bourges.\n\nContraintes : néant.', 'A N N E X E I I (*)'),
    ('A C C O R D\n\nArticle 1er\n\nDéfinitions.', 'Article 2'),
])
def test_internal_annex_labels(first, next_):
    out = rows(PAIR + '## Article Annexe\n\n' + first + '\n\n' + next_ + '\n\nTexte.')
    assert any(s.startswith(next_) for k, s in out if k in ('heading', 'annex', 'provision'))


@pytest.mark.parametrize('direction', [  # 1724:18959, 1751:1462, 1946:22346, 1954:12522
    'Par. 2. 1.125-4 is amended by:', 'Par. 2. Section 1.461-2T is removed.',
    '2. Amend § 1304.2 by:', '2. Add Sec.  880.6855 to subpart G to read as follows:',
])
def test_register_instructions(direction):
    auth = 'Paragraph 1. The authority citation for part 1 continues to read in part as follows:\n\n## Authority:\n\n26 U.S.C. 7805 * * *'
    out = rows(LEAD + PART + auth + '\n\n' + direction + '\n\n' + FILED)
    assert ('provision', direction) in out


@pytest.mark.parametrize('h', ['## I. National Technology Transfer and Advancement Act of 1995',
                                'Discussion of Comments'])  # 1739:10303, 1679:8790
def test_register_heading(h):
    assert ('heading', h) in rows(LEAD + 'Section 630.305\n\nText.\n\n' + h + '\n\nDiscussion.\n\n' + FILED)


def test_end_of_contents():  # 1657:113590
    h = 'Subpart A--Background and Summary'
    s = 'Subpart G--Monitoring Emissions: Process Sources [Reserved]\n\n    Authority: 42 U.S.C. 7601 and 7651 et seq.'
    assert ('heading', h) in rows(LEAD + s + '\n\n' + h + '\n\n\nSec. 74.1  Purpose and scope.\n\nBody.\n\n' + FILED)


def test_second_decision():  # 55:1641
    h = 'Entscheidung des Bundesverfassungsgerichts'
    out = rows('Bundesgesetzblatt\n' + h + '\nGesetzeskraft.\nBonn, den 14. Mai 1999\nUnterschrift\n' + h + '\nAus dem Urteil ...')
    assert ('heading', h) in out and sum(h in s for k, s in out) == 2


def test_ordinance_after_contents():  # 94:1275
    s = 'Bundesgesetzblatt\nNr. 47\n\nTag Inhalt Seite\n8.10.64 Bekanntmachung ................ 1328\n\n'
    assert any(t.startswith('Verordnung\n') for k, t in rows(s + 'Verordnung\nüber die Gewährung von Vorrechten und Befreiungen\nVom 12. Oktober 1964'))


def test_dateline_interleaved_with_nested_text():
    # A dateline inside the open section cannot be a sibling of the
    # section if the next printed lines also belong to that section.
    from compiler.tests.gazette.test_annex_nesting import BGBL
    text = BGBL.decode().split('Seite 9 von')[0]
    stamp = 'Bonn, den 5. Januar 1970'
    out = rows(text + stamp + '\nDer Bundesminister\n' + 'Fortsetzung.\n' * 14)
    assert any(k == 'signature' and s.startswith(stamp) for k, s in out)
