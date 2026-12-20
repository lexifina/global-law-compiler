"""Run with candidate root on PYTHONPATH. All labels and dates are opaque."""
import unittest
from compiler.ids import keys, spans, canon

CASES = {
    "common": "section 12A(1)", "civil": "artículo 2 bis ter quater",
    "islamic_hijri": "المادة ١٤ لسنة ١٤٤٢ هـ", "mixed": "§ ١ – 2",
    "customary": "tikanga Māori", "socialist": "Điều 2 đ",
    "devanagari": "धारा ३", "chinese": "第十二條之一",
    "thai_buddhist": "มาตรา ๗ พ.ศ. ๒๕๖๖", "cyrillic": "статья 1.1",
    "greek": "Άρθρο πρώτο", "hebrew": "סעיף א׳ תשפ״ד",
    "ethiopic": "አንቀጽ ፲፪ ፳፻፲፭ ዓ.ም.", "persian_solar": "ماده ۳ سال ۱۴۰۲ شمسی",
    "japanese_era": "令和四年六月一七日法律第六八号", "rtl": "\u200fبند (٣)\u200e",
    "decision": "ECLI:XX:TEST:2020:1 § 12 → Art. 3(1)",
}

class TestGlobal(unittest.TestCase):
    def test_roundtrip(self):
        for name, value in CASES.items():
            with self.subTest(name=name):
                data = ("§" + value + "🞄").encode()
                th = keys.text_key(data)
                ab = spans.chars_to_bytes(data, 1, 1+len(value))
                self.assertEqual(value.encode(), spans.check_span((th,*ab), {th:data}))
                self.assertNotEqual(keys.pexpr_key(value), keys.pexpr_key(value+"!"))

    def test_streamed_page_map(self):
        for name, value in CASES.items():
            with self.subTest(name=name):
                b=value.encode()
                pages=[(1,0,len(b))]
                r=spans.text_record(b,b"source","layer@1","a"*64,"text_layer",iter(pages))
                self.assertEqual(r["page_map"],[list(pages[0])])

    def test_streamed_path(self):
        tree="t:"+"1"*64
        for i,name in enumerate(CASES,1):
            with self.subTest(name=name):
                self.assertEqual(keys.node_key(tree,[2,i]),keys.node_key(tree,iter([2,i])))

    def test_digest_grammar(self):
        for suffix in ["\n", "\r", " ", "\u2028"]:
            with self.subTest(suffix=suffix):
                h="a"*64+suffix
                self.assertFalse(canon.is_sha256(h) or canon.is_key("t:"+h,"tree"))

if __name__=="__main__": unittest.main()
