"""Cut invariance at repeated quotations; expression hash oracle for these fixtures."""
import hashlib
import struct
import unicodedata
import unittest

from compiler.ids import keys


CASES = {
    'common': 'section 3(1)', 'civil': 'art. 3 bis', 'Islamic': 'المادة ٣',
    'customary': 'rule III', 'mixed': 'artikel 3 ter', 'socialist': 'Điều 3',
    'Arabic-Indic RTL': 'بند ١٢', 'Devanagari': 'धारा १२', 'CJK': '第十二条',
    'Thai': 'มาตรา ๑๒', 'Cyrillic': 'ст. 12', 'Greek ordinal': 'άρθρο πρώτο',
    'Hebrew': 'סעיף י״ב', 'Ethiopic': 'አንቀጽ ፲፪', 'suffix': 'Art. 12 quater',
    'Hijri': '١٤٤٥ هـ', 'solar Persian': 'سال ۱۴۰۲', 'Buddhist': 'พ.ศ. ๒๕๖๗',
    'Japanese era': '令和六年', 'Ethiopian year': '፳፻፲፮ ዓ.ም.', 'Hebrew year': 'תשפ״ד',
    'L0': 'Art. 2 § 1', 'L1': 'clause II', 'L2 to court': 'ECLI:XX:YY:2024:1',
    'L3': 'reg. 12', 'L4': '§ 12(a)', 'L5': 'by-law 12', 'J1': 'Act 1 s.2',
    'J2': 'Art. 12', 'J3 to L0': 'art. 12 dyrektywy', 'J4': '§ 12 Abs. 1',
}


def expected(text):
    # Fixture alphabet excludes C0 separators outside Unicode White_Space.
    assert not set(text).intersection('\x1c\x1d\x1e\x1f')
    norm = ' '.join(unicodedata.normalize('NFC', text).split())
    part = norm.encode()
    wire = b'glc-hash/1\0\0\0\0\x05pexpr' + struct.pack('>IQ', 1, len(part)) + part
    return norm, 'e:' + hashlib.sha256(wire).hexdigest()


def probe(label):
    text = f'«{label}»\t«{label}»e\u0301'
    data = text.encode()
    sha = hashlib.sha256(data).hexdigest()
    points = [0]
    for char in text:
        points.append(points[-1] + len(char.encode()))
    spans = []
    for a, b in zip(points, points[1:]):
        spans.extend([(sha, a, a), (sha, a, b)])
    words = keys.enacted_text({sha: data}, spans)
    return (words, keys.pexpr_key(words)), expected(text), keys.pexpr_key(words + '!')


class AdjacentQuotes(unittest.TestCase):
    def test_cuts(self):
        for frame, label in CASES.items():
            with self.subTest(frame=frame):
                actual, oracle, changed = probe(label)
                self.assertEqual(actual, oracle)
                self.assertNotEqual(actual[1], changed)
