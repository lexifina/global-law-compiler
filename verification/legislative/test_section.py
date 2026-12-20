"""Independent markup inclusion and projected interval controls, not release gates."""
from unittest import TestCase
from section import compare, expected

DOC = '''<MeasureDoc xmlns="urn:leg"><Description>A&amp;é</Description>
<Bill><BillSection>1<Fragment><BillSection>2</BillSection></Fragment>:
<Act>3</Act></BillSection><BillSection>4</BillSection></Bill></MeasureDoc>'''.encode()
TEXT = 'A&é\n1 2:34'.encode()

# kind, containing provision index or None, quoted, byte start, byte end
ROWS = [('provision', None, False, 5, 10), ('division', 0, True, 7, 8),
        ('provision', None, False, 10, 11)]

class Section(TestCase):
    def test_structure(self):
        self.assertEqual(expected(DOC), ('A&é12:34', [
            ('provision', None, False, 3, 7), ('division', 0, True, 4, 5),
            ('provision', None, False, 7, 8)]))
        self.assertEqual(compare(DOC, TEXT, ROWS), (2, 1))

    def test_not_just_counts_or_parent_containment(self):
        for wrong in [('provision', None, False, 7, 8), ('division', 1, True, 7, 8),
                      ('division', 0, False, 7, 8), ('division', 0, True, 8, 9),
                      ('division', 0, True, -4, 8), ('division', 0, True, 7, 99)]:
            with self.subTest(wrong=wrong), self.assertRaises(ValueError):
                compare(DOC, TEXT, [ROWS[0], wrong, ROWS[2]])

    def test_shift_after_repeated_identical_label(self):
        xml = b'<MeasureDoc><Bill><BillSection>1</BillSection><BillSection>1</BillSection></Bill></MeasureDoc>'
        with self.assertRaises(ValueError):
            compare(xml, b'11', [('provision', None, False, 0, 1)] * 2)

    def test_unknown_section_context_is_not_silently_dropped(self):
        with self.assertRaises(ValueError):
            expected(b'<MeasureDoc><BillSection>1</BillSection></MeasureDoc>')

    def test_other_text_or_split_codepoint(self):
        for data, rows in [(TEXT.replace(b'3', b'2'), ROWS), (TEXT, [('provision',None,False,3,10)] + ROWS[1:])]:
            with self.assertRaises(ValueError):
                compare(DOC, data, rows)
