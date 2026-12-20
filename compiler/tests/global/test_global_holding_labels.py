"""Cross-holding homonyms: neither identical paths nor NFC output imply shared origin."""
import hashlib
import unittest
import unicodedata

from compiler.ids import keys, spans


class HoldingLabels(unittest.TestCase):
    def test_homonyms(self):
        # Same local path in two national indexes and an international one.
        for label in ('مادة ١', 'धारा १', '第一条', 'ጽሑፍ ፩', 'ข้อ ๑', 'סעיף א׳',
                      'Άρθρο 1', 'статья 1', 'Article 1 bis'):
            digest = keys.source_key(label.encode())
            origins = {keys.acquisition_key(digest, holding, 'acts/1', 'release', '1')
                       for holding in ('national/a', 'national/b', 'international/a')}
            self.assertEqual(len(origins), 3)

    def test_extracted_not_received(self):
        for title in ('İdare', 'Άρθρο', 'Điều', 'Artículo'):
            raw = [unicodedata.normalize(form, title) for form in ('NFC', 'NFD')]
            self.assertEqual(len({keys.source_key(x.encode()) for x in raw}), 2)
            texts = set()
            for source in raw:
                clean = unicodedata.normalize('NFC', source)
                data = ('§ ' + clean + ' »').encode()
                text = keys.text_key(data)
                texts.add(text)
                self.assertEqual(text, hashlib.sha256(data).hexdigest())
                pair = spans.chars_to_bytes(data, 2, 2 + len(clean))
                self.assertEqual(spans.check_span((text, *pair), {text: data}), title.encode())
            self.assertEqual(len(texts), 1)

    def test_line_boundaries(self):
        clean = 'İdare\n§ ١'.encode()
        originals = {clean.replace(b'\n', ending) for ending in (b'\r', b'\r\n', b'\n')}
        self.assertEqual(len({keys.source_key(x) for x in originals}), 3)
        for source in originals:
            normalized = source.replace(b'\r\n', b'\n').replace(b'\r', b'\n')
            text = keys.text_key(normalized)
            self.assertEqual(text, hashlib.sha256(clean).hexdigest())
            pair = spans.chars_to_bytes(normalized, 6, 9)
            self.assertEqual(spans.check_span((text, *pair), {text: normalized}), '§ ١'.encode())
