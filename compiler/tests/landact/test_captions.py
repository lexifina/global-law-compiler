"""Captions carried at the end of an article (AST wave 2, F5): the next part's title or the next article's caption,
printed above that article's heading, is a heading, not the end of the article before. Excerpts of held
sources (articles shortened): l:me-danilovgrad regulation 2023/1587, l:me-gusinje regulation 2025/537,
l:mk-gostivar statute 2006/07-6-1."""
import pytest
from .test_merged_parts import build


ME = '''---
title: "Odluka o komunalnom redu"
language: "cnr"
---

1587.
Skupština opštine Danilovgrad donijela je
ODLUKU
o komunalnom redu
## Član 1
Ovom odlukom propisuju se uslovi i način održavanja komunalnog reda, i to:
8) druga pitanja od značaja za korišćenje, čuvanje i održavanje javnih površina.
Rodna senzitivnost
## Član 2
Izrazi koji se u ovoj odluci koriste za fizička lica u muškom rodu podrazumijevaju iste izraze
u ženskom rodu.
II. UREĐENJE GRADA
## Član 3
Pod uređenjem grada podrazumijeva se uređenje ulica, trgova i zemljišta ispred zgrada.
'''

MK = '''---
title: "Statuti i Komunës së Gostivarit"
language: "sq"
---

Në bazë të nenit 36 të Ligjit për vetëqeverisjen lokale, Këshilli i Komunës së Gostivarit miratoi
STATUTIN E KOMUNËS SË GOSTIVARIT

## Neni 7
Komuna ka stemën dhe flamurin.

## Neni 8
Vula e Komunës është e rrumbullakët, në të cilën shkruan: "Republika e
Maqedonisë- Komuna e Gostivarit –Gostivar"

II. ORGANIZIMI DHE                 PUNA       E
ORGANEVE TË KOMUNËS

1. Këshilli

a) Konstituimi

## Neni 9
Konstituimi i Këshillit bëhet me verifikimin e mandatit të anëtarëve të Këshillit.
'''


def _heads_and_ends(text, unit):
    rows, _ = build(text, unit)
    data = text.encode()
    get = lambda n: data[n['segments'][0][1]:n['segments'][-1][2]].decode()
    heads = [get(n) for n in rows if n['kind'] == 'heading' and (n.get('ext') or {}).get('role') == 'division_head']
    ends = [get(n).rstrip().split('\n')[-1] for n in rows if n['kind'] == 'provision']
    return heads, ends


def test_caption_and_part_title_before_the_next_article_are_headings():
    heads, ends = _heads_and_ends(ME, 'l:me-danilovgrad')
    assert heads == ['Rodna senzitivnost', 'II. UREĐENJE GRADA']
    assert ends == ['8) druga pitanja od značaja za korišćenje, čuvanje i održavanje javnih površina.',
                    'u ženskom rodu.', 'Pod uređenjem grada podrazumijeva se uređenje ulica, trgova i zemljišta ispred zgrada.']


def test_part_chapter_and_section_titles_before_the_next_article():
    heads, ends = _heads_and_ends(MK, 'l:mk-gostivar')
    assert ' '.join(heads).split() == ('II. ORGANIZIMI DHE PUNA E ORGANEVE TË KOMUNËS 1. Këshilli a) Konstituimi').split()
    assert ends[1] == 'Maqedonisë- Komuna e Gostivarit –Gostivar"'


@pytest.mark.parametrize('a,b', [
    ('površina.\nRodna', 'površina i\nRodna'),                 # a sentence going on over the line
    ('površina.\nRodna senzitivnost', 'površina:\n- javne površine'),     # a list item
    ('rodu.\nII. UREĐENJE GRADA', 'rodu.\nUređenje grada 2024'),          # a number in the line
    ('rodu.\nII. UREĐENJE GRADA', 'rodu.\nOdredbe\nOpšte\nOstale'),       # three plain lines
])
def test_caption_controls(a, b):
    heads, _ = _heads_and_ends(ME.replace(a, b), 'l:me-danilovgrad')
    assert all(not h.startswith(b.split('\n')[1]) for h in heads)


@pytest.mark.parametrize('first,second', [
    ('Selia e Komunës së Gostivarit është në qytetin e', 'Gostivarit, bulevardi "Braqa Gjinoski" nr. 61 .'),
    ('Me këtë statut të Komunës së Gostivarit', '(në tekstin e mëtutjeshëm: Komuna), në pajtim me ligjin.'),
])
def test_wrapped_first_sentence_is_no_caption(first, second):
    # l:mk-gostivar statute 2006/07-6-1, Neni 5 and Neni 2
    text = MK.replace('## Neni 7\nKomuna ka stemën dhe flamurin.', '## Neni 7\n' + first + '\n' + second)
    rows, _ = build(text, 'l:mk-gostivar')
    assert not [n for n in rows if (n.get('ext') or {}).get('role') == 'caption']


@pytest.mark.parametrize('block,head', [
    ('IV. Kryerja e punëve sipas parimit të\nsubsidiaritetit', 'IV. Kryerja e punëve sipas parimit të subsidiaritetit'),
    ('b) Të drejtat dhe obligimet e anëtarëve të\nKëshillit.', 'b) Të drejtat dhe obligimet e anëtarëve të Këshillit.'),
    ('V. Informimi i qytetarëve dhe qasja e lirë\n\nnë informatat me karakter publik',
     'V. Informimi i qytetarëve dhe qasja e lirë në informatat me karakter publik'),
    ('ç) Tribuna publike, anketa dhe propozime', 'ç) Tribuna publike, anketa dhe propozime'),   # l:mk-cair Neni 79
    ('dh) Komisionet e Këshillit', 'dh) Komisionet e Këshillit'),                              # Albanian digraph letter
])
def test_wrapped_part_title(block, head):
    # l:mk-gostivar statute 2006/07-6-1: part and section titles wrapped over two lines
    text = MK.replace('II. ORGANIZIMI DHE                 PUNA       E\nORGANEVE TË KOMUNËS\n\n1. Këshilli\n\na) Konstituimi',
                      block)
    heads, _ = _heads_and_ends(text, 'l:mk-gostivar')
    assert ' '.join(heads).split() == head.split()


@pytest.mark.parametrize('line', [
    'Me vendim Këshilli regullohen edhe Çështje tjera në kompetencë të tij',          # l:mk-cair, eleven words
    'Pomoćnik Glavnog administratora za svoj rad odgovara Glavnom administratoru',    # l:me-ulcinj 2023/1598
    '1.   Týmto nariadením nie sú dotknuté práva a povinnosti vyplývajúce zo zákona',  # l:sk-zvolen 2025/240
])
def test_sentences_without_end_stop_stay(line):
    text = MK.replace('II. ORGANIZIMI DHE                 PUNA       E\nORGANEVE TË KOMUNËS\n\n1. Këshilli\n\na) Konstituimi',
                      line)
    heads, _ = _heads_and_ends(text, 'l:mk-gostivar')
    assert not heads

