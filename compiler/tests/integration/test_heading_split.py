import unittest

if __package__:
    from .heading_split import replay
    from .whole import expression
else:
    from heading_split import replay
    from whole import expression


class Heading(unittest.TestCase):
    def check(self, data, left, right, expected):
        self.assertEqual(replay(data.encode(), expression(left), expression(right)), expected)

    def test_residue(self):
        self.check(' ## New Act\r\nBody', 'Body', 'Act Body', 'line-token')

    def test_reverse(self):
        self.check('# Two words\nB', 'words B', 'B', 'token-line')

    def test_agree(self):
        self.check('### Title\nAB', 'AB', 'AB', 'both')

    def test_mismatch(self):
        self.check('# A B\nC', 'C', 'D', 'neither')

    def test_false_heading(self):
        self.check('Article I\nText', 'Text', 'Text', 'no-heading')

    def test_do_not_use_body_as_heading(self):
        self.check('#\n正文', '正文', '', 'no-heading')

    def test_raw_equality(self):
        self.check('## α β\nC', '## α β C', '## α β C', 'raw')

    def test_unequal_two_heading_cuts(self):
        self.check('## New Act\n\n## Chapter A\nBody', 'Body', 'Act ## Chapter A Body', 'block-token')

    def test_one_line_has_priority(self):
        self.check('## New Act\n## More\nB', '## More B', 'Act ## More B', 'line-token')

    def test_later_heading_is_not_leading(self):
        self.check('## An Act\nA\n## More\nB', 'A B', 'Act A ## More B', 'neither')

    def test_unicode_leading_block(self):
        self.check('# 法 例\r\n \t\r\n## Valid\n\nC', '例 ## Valid C', 'C', 'token-block')
