"""Recall probe: candidate runs, not a parser or proof of peer status."""
import re
import unittest


FORMS = (
    ('Madde', '123'), ('المادة', '١٢٣'), ('ماده', '۱۲۳'), ('دفعہ', '۱۲۳'),
    ('धारा', '१२३'), ('סעיף', '123'), ('አንቀጽ', '፩፪፫'), ('第条', '一二三'),
    ('Статья', '123'), ('Άρθρο', '123'), ('มาตรา', '๑๒๓'), ('제조', '１２３'),
    ('Հոդված', '123'), ('მუხლი', '123'), ('ধারা', '১২৩'), ('ပုဒ်မ', '၁၂၃'),
    ('ມາດຕາ', '໑໒໓'), ('މާއްދާ', '123'), ('第條', '一二三'), ('Чл.', '123'),
    ('Điều', '123'), ('Art.', '123'), ('§', '123'), ('Article', '123'), ('Articolul', '123'),
)
PREFIX = '|'.join(map(re.escape, [x for x, _ in FORMS if x not in ('第条', '第條', '제조')]
                     + ['Artículo', 'Artigo', 'Section', 'Član', 'Член', 'مادة', 'المادّة']))
LABEL = re.compile(
    rf'(?<!\w)(?P<tag>{PREFIX}|第|제)\s*[:.\-–]?\s*[(（]?\s*'
    r'(?P<num>\d{1,4}|[一二三四五六七八九十百零]{1,5}|[፩-፱])(?!\d)'
    r'[)）]?(?P<end>\s*[条條조]|[º°]?(?!\w))', re.I)


def number(raw):
    if raw.isdecimal():
        return int(raw)
    if raw in '፩፪፫፬፭፮፯፰፱':
        return ord(raw) - ord('፩') + 1
    digits = '〇一二三四五六七八九'
    if '百' in raw:
        d = '[一二三四五六七八九]'
        if not re.fullmatch(f'{d}百(?:零{d}|{d}十{d}?)?', raw):
            return None
        return 100 * digits.index(raw[0]) + (number(raw[2:].lstrip('零')) if raw[2:] else 0)
    if '零' in raw:
        return None
    a, sep, b = raw.partition('十')
    if sep and len(a) <= 1 and len(b) <= 1 and '十' not in b:
        return (digits.index(a) or 1) * 10 + digits.index(b)
    return digits.index(a) if not sep and len(a) == 1 else None


def labels(text):
    for m in LABEL.finditer(text):
        tag, suffix = m['tag'].casefold(), m['end'].strip()
        if tag == 'articolul' and re.match(r'[ \t]+alineatul\b', text[m.end():], re.I):
            continue
        if tag in ('第', '제') and suffix not in ('条', '條', '조'):
            continue
        pos = m.start()
        lead = text[text.rfind('\n', 0, pos) + 1:pos].strip()
        bol = not lead or bool(re.fullmatch(r'#{1,6}', lead))
        if re.match(r'[.-]\d', text[m.end():m.end()+2]):
            continue
        if not bol and not re.match(r'[ \t]*[-–—‐‑]', text[m.end():m.end()+12]):
            continue
        if suffix == '조' and text.startswith('부터', m.end()):
            continue
        if lead.startswith('#') and re.match(r'[ \t]*\r?\n\s*' + re.escape(m[0]) + r'(?!\d)',
                                              text[m.end():m.end()+128]):
            continue
        n = number(m['num'])
        if n is not None:
            yield tag, n, pos, ('inline' if not bol else 'wrap' if '\n' in m[0] else 'line')


def runs(marks):
    run = []
    for mark in marks:
        if run and (mark[0] != run[-1][0] or mark[1] != run[-1][1]+1):
            if len(run) >= 2:
                yield run
            run = []
        run.append(mark)
    if len(run) >= 2:
        yield run


def distinct(run):
    owners = [x[-1] for x in run]
    return None not in owners and len(set(owners)) == len(run)


class Consecutive(unittest.TestCase):
    def test_peer_recall(self):
        for tag, digits in FORMS:
            for wrapped in (True, False):
                with self.subTest(tag=tag, wrapped=wrapped):
                    left, right = ((tag[0], tag[1:]) if tag[0] in '第제' else (tag, ''))
                    pieces = [left + ('\n' if wrapped else ' ') + d + right + ' – X.' for d in digits]
                    text = ('\n' if wrapped else ' ').join(pieces)
                    starts = [text.index(piece) for piece in pieces]
                    marks = list(labels(text))
                    self.assertEqual([m[2] for m in marks], starts)
                    self.assertEqual([m[1] for m in marks], [1, 2, 3])
                    self.assertEqual([marks], list(runs(marks)))
                    for owners, ok in (((0, 1, 2), True), ((0, 0, 0), False),
                                       ((0, None, 2), False), ((0, 1, 0), False)):
                        self.assertEqual(distinct([(*m, i) for m, i in zip(marks, owners)]), ok)

    def test_presentation(self):
        marks = list(labels('## Điều 1. X\n### Điều 2. Y'))
        self.assertEqual([1, 2], [m[1] for m in marks])
        self.assertEqual([], list(labels('§ 159.007\narticle 63-7')))

    def test_heading_echo_and_range(self):
        marks = list(labels('## 第一条\n\n第一条 X\n## 第二条\n\n第二条 Y'))
        self.assertEqual([1, 2], [m[1] for m in marks])
        self.assertEqual([], list(runs(labels('제1조(시행일)\n제2조부터 제4조까지 생략'))))

    def test_treaty_and_basic_law(self):
        text = '  ARTICOLUL 6\nX.\n Articolul 7\nY.\narticolul 8 alineatul (1)'
        self.assertEqual([6, 7], [m[1] for m in labels(text)])
        self.assertEqual([144, 145], [m[1] for m in labels('# 第一百四十四條\n# 第一百四十五條')])
        self.assertEqual([], list(labels('conform articolul 89\n第百百條\n第一百二條')))

    def test_nonpeers(self):
        self.assertEqual([], list(runs(labels('Article 1\nArticle 3\n§ 4\nsee § 5.'))))
