"""Native article labels interleaved with operative text in gazettes."""
import unittest


class GazetteRuns(unittest.TestCase):
    def check(self, unit, articles):
        from compiler.frontends.gazette import adapter
        from glcv import keys
        text = "# Record\n\n"
        expected = []
        for line in articles:
            expected.append(len(text.encode()))
            text += line + "\n\n"
        row = dict(unit=unit, act="acts/1", path="acts/1.md", work="w:" + unit + "/acts/1",
                   expression="current", holding=unit, retrieved_from="file:/fixture/test.md",
                   release="fixture")
        out = {}
        adapter.emit(out, row, text.encode(), keys, "test")
        self.assertEqual([n["segments"][0][1] for n in out["node"]
                          if n["kind"] == "provision"], expected)

    def test_vietnam(self):
        self.check("2:vn-congbao-secondary", ["Điều 1. Phạm vi điều chỉnh\nNội dung.",
                                              "Điều 2. Đối tượng áp dụng\nNội dung.",
                                              "Điều 3. Giải thích từ ngữ\nNội dung."])

    def test_chile(self):
        self.check("2:cl-diario-oficial-national-r2-b86", [
            "Artículo 1º. Las concesionarias de radiodifusión televisiva de libre recepción deberán transmitir programas culturales en los horarios establecidos en esta norma.",
            "Artículo 2°. Condiciones.", "Artículo 3°. Plazos."])

    def test_turkey(self):
        self.check("2:tr-resmi-gazete-national-acts-2023-2026-delta-wla-r2-mena", [
            "MADDE 1- (1) " + "Ankara’da imzalanan anlaşma " * 6 + "onaylanmıştır.",
            "MADDE 2- (1) Bu Kanun yayımı tarihinde yürürlüğe girer.",
            "MADDE 3- (1) Bu Kanun hükümlerini Cumhurbaşkanı yürütür."])

    def test_mixed_ordinals(self):
        self.check('2:cl-diario-oficial-national-r2-b86', [
            'Artículo 1º. Las ' + 'condiciones ' * 12,
            'Artículo 2°. Plazos.', 'Artículo 3°. Forma.',
            'Artículo 4°. El ' + 'plazo ' * 20, 'Artículo 5°. Forma.'])

    def test_not_a_supported_run(self):
        from compiler.frontends.gazette.split import split_text
        lead = 'MADDE 1- (1) ' + 'metin ' * 25
        tail = ['MADDE 2- (1) Son.', '', 'MADDE 3- (1) Son.']
        for lines in ([lead, '', tail[-1]], [lead, '', lead, ''] + tail,
                      ['“Alıntı:', '', lead, ''] + tail + ['”'],
                      ['“\"Alıntı:', '', lead, ''] + tail + ['\"”'],
                      ['según el', lead, ''] + tail):
            with self.subTest(lines=lines):
                self.assertNotIn(['art:1'], [c['path'] for c in split_text(lines) or []])

    def test_double_digit_body(self):
        self.check('2:cl-diario-oficial-national-r2-b86', [
            f'Artículo {i}. ' + ('Las condiciones ' * 12 if i == 10 else 'Plazos.')
            for i in range(1, 12)])
