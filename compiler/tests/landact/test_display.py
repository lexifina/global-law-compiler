"""Displayed boundaries across a marked run, including closing and parallel text."""
import pytest
from compiler.tests.landact.test_adapter import bundle, rec, all_pass


def parts(text):
    raw = text.encode()
    b, _ = bundle([(rec('demo'), raw)])
    all_pass(b)
    return [(n['kind'], b''.join(raw[a:e] for _, a, e, _ in n['segments']).decode())
            for n in b.rows('node') if n['kind'] not in ('instrument', 'division')]


def test_sections_are_not_single_context_gap():
    p = parts('# Ordinance\n\n## Section 1.\nTitle. - The ordinance.\n\n'
              '      ARTICLE II\n      SCOPE\n\n## Section 2.\nIt applies.\n\n'
              '## Section 3.\nIt takes effect.\n\n      ARTICLE III\n      EXPIRATION\n\n'
              '## Section 4.\nIt expires.\n')
    assert [x.split('\n')[0] for k, x in p if k == 'provision'] == [f'## Section {i}.' for i in range(1, 5)]
    assert any(x.startswith('ARTICLE II') for k, x in p if k == 'heading')


@pytest.mark.parametrize('before,head,after', [
    ('## 15.§\n15.§\nA támogatást folyósítja.\n',
     'A támogatás felhasználásának ellenőrzése és\nA támogatás megszűnése', '## 16.§\n16.§'),
    ('## Artículo 7\nArtículo 7\nDe lunes a viernes.', 'INFRACCIONES Y SANCIONES', '## Artículo 8'),
    ('Uchwala się co następuje:', 'Rozdział 1.\n     Ustalenia ogólne', '## § 1.'),
    ('Vu le texte.', 'Hoofdstuk 1 Algemene bepalingen', '## Artikel 1'),
])
def test_heading_before_first_or_next(before, head, after):
    p = parts(f'# Tekst\n\n{before}\n     {head}\n\n{after}\n\nText.\n\n## § 20.\nNext.')
    assert ('heading', head) in p


def test_explanation_folio():
    p = parts('# Order\n\n## Pasal 1\nText.\n\nPENJELASAN\n\n## Pasal 80\nCukup Jelas.\n\n45\n\n'
              '## Pasal 81\nCukup Jelas.')
    assert ('furniture', '45') in p
    assert any(x.endswith('Cukup Jelas.') for k, x in p if k == 'note')


@pytest.mark.parametrize('text', [' ' * 72 + 'Wiceprzewodniczący\n' + ' ' * 72 + 'Rady Miasta',
                                  'Vila/SC, 13 de julho de 2020.\n\nPrefeito Municipal'])
def test_closing(text):
    p = parts('# Municipal\n\n## Art. 0\nStart.\n\n## Art. 1\nAprovado.\n\n' + text)
    assert ('furniture', text.strip()) in p


def test_interleaved_instrument():
    p = parts('# Journal\n\n## § 3.\nPostanowienie.\n\nUCHWAŁA NR V/2011\n\nNa podstawie art. 18'
              + ' ' * 33 + 'przez to\nz dnia 8 marca' + ' ' * 38 + 'lub przez\n'
              + ' ' * 49 + '7)    Uczeń – należy przez to\n\n## § 1.\nTekst.')
    assert any(k == 'unparsed' and '7)' in x for k, x in p)


def test_annex_sequence():
    p = parts('# Journal\n\n## § 5.\nStart.\n\n## § 6.\nPostanowienie.\n' + ''.join(
        '\n' + ' ' * 40 + f'Załącznik Nr {i}\n' + ' ' * 40 + 'do uchwały\nTable\n' for i in (1, 2, 3)))
    assert sum(k == 'annex' for k, _ in p) == 3


def test_contents_before_operative_heading():
    p = parts('# 条例\n\n条例第３号\n目次\n第１章　総則（第１条―第２条）\n第２章　期間（第３条）\n附則\n第１章　総則\n'
              '第１条　期間を定める。\n第２条　本条を適用する。')
    assert any(k == 'note' and x.startswith('目次') and x.endswith('附則') for k, x in p)
    assert ('heading', '第１章　総則') in p


@pytest.mark.parametrize('heading,nested', [('CAPÍTULO II\nADMINISTRAÇÃO', 'Seção I\nDa Direção'),
                                            ('BAB II\nPENETAPAN', 'Bagian Kesatu\nTata Cara')])
def test_nested_titles(heading, nested):
    p = parts('# Title\n\n## Art. 1\nThis applies.\n\n' + heading + '\n\n' + nested + '\n\n## Art. 2\nText.')
    assert ('heading', heading) in p
    assert ('heading', nested) in p


def test_dont_detach_citation_or_body():
    text = '1. Este artículo se refiere al\nCapítulo 1 de la presente norma.\nQueda vigente.'
    p = parts('# Norma\n\n## Artículo 1\n' + text + '\n\n## Artículo 2\nTexto.')
    assert any(k == 'provision' and text in x for k, x in p)


@pytest.mark.parametrize('other, width', [('z kolejnego ustępu podano słowa', 60),
                                           ('około 30,00 zł na rok', 64)])
def test_staggered_columns(other, width):
    from compiler.frontends.landact.display import mixed_start
    # The print layer alternates full left-only and right-only rows.
    left = '## § 3.\nOdpłatność za cały rok wynosi\n'
    body = left + ' ' * 61 + 'dane zawarte w wykazie\n   dla każdego uczestnika\n' + ' ' * width + other
    raw = ('żółć\n' + body).encode()
    cut = mixed_start(raw, len('żółć\n'.encode()), len(raw))
    assert cut == raw.index(b'dane')


@pytest.mark.parametrize('x, mid, y', [(61, 'za rok', 61), (61, 'dla każdego uczestnika', 47),
                                       (61, ' ' * 61 + 'dla każdego uczestnika', 61),
                                       (30, 'dla każdego uczestnika', 30),
                                       (61, 'dla każdego uczestnika', 0)])
def test_not_staggered(x, mid, y):
    from compiler.frontends.landact.display import mixed_start
    raw = ('## § 8.\nOdpłatność za cały rok wynosi\n' + ' ' * x + 'dane zawarte w wykazie\n'
           + mid + '\n' + ' ' * y + 'z kolejnego ustępu podano słowa').encode()
    assert mixed_start(raw, 0, len(raw)) is None


@pytest.mark.parametrize("division", ["ROZDZIAŁ V", "Rozdział 3.", "Dział II"])
def test_polish_heading_opposite_list(division):
    body = ("# Journal\n\n## § 18.\n\n1. Dodatek za warunki pracy przyznaje:\n"
            + " "*24 + division + "\n" + " "*18 + "Dodatek za warunki pracy" + " "*24 + "1)    nauczycielowi - dyrektor szkoły;\n\n"
            + "## § 16.\n\n" + ("Fragment tekstu dla nauczycieli" + " "*30 + "Kolejny fragment tekstu.\n")*45)
    rows = parts(body)
    assert not any(division in text for kind, text in rows if kind == "provision")
    assert any(text.startswith(division) and "1)" in text for kind, text in rows if kind == "unparsed")


@pytest.mark.parametrize("heading,next_line", [
    ("Dział 854", "Opieka wychowawcza                          1) finanse"),
    ("Rozdział I", "Dodatek za warunki pracy"),
    ("Rozdział I", "Dodatek za warunki pracy      1) obowiązuje"),
    ("Rozdział I", "Dodatek za warunki pracy                    Dochody"),
])
def test_chapter_not_facing(heading, next_line):
    from compiler.frontends.landact.display import mixed_start
    b = ("## § 1.\n\nPrzepisy.\n" + heading + "\n" + next_line).encode()
    assert mixed_start(b, 0, len(b)) is None
