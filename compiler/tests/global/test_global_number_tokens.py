"""Provision order is independent of capitals in the designator."""
import hashlib
import unittest

from test_global_quote_extent import CASES, absorb
from tlg_expected import known


FORMS = ('Article {}.', 'ARTICLE {}.', 'ARTÍCULO {}.', 'ARTICULO {}.',
         'SECTION {}.', 'SEC. {}.', 'ARTIGO {}.', 'มาตรา {}', 'المادة {}:', '第{}条')


def measured(ctx, form, seq, kind='provision', detector=absorb):
    lines = ['The previous text ends here. ' + ctx + ' ends here.']
    offsets = []
    if kind == 'provision':
        lines.insert(0, form.format(seq[0]))
    for n in (seq[1:] if kind == 'provision' else seq):
        offsets.append(len(('\n'.join(lines) + '\n').encode()))
        lines.extend([form.format(n), 'This rule applies.'])
    data = '\n'.join(lines).encode()
    sha = hashlib.sha256(data).hexdigest()
    row = dict(tree_id='t', kind=kind, node_key='n', segments=[[sha, 0, len(data)]])
    if kind == 'provision':
        row['label_raw'] = form.format(seq[0])
    hits = detector.scan_tree([row], {sha: data}.get)
    return [(h.offset, h.conf) for h in hits if h.cls == 'provision' and h.offset in offsets], offsets


@unittest.skipUnless(absorb, 'shared detector required')
class NumberTokens(unittest.TestCase):
    def check_order(self, forms, digits, kind, mode=None):
        for name, context in CASES.items():
            for form in forms:
                for seq, expected in [(digits, 'high'), (digits[::-1], 'low')]:
                    if mode and expected != mode:
                        continue
                    with self.subTest(name=name, form=form, seq=seq):
                        hits, offsets = measured(context, form, seq, kind)
                        self.assertEqual(hits, [(p, expected) for p in offsets])

    def test_controls(self):
        for kind in ('provision', 'preamble'):
            self.check_order(FORMS[1:7], '23', kind, 'low')
            self.check_order([FORMS[7]], '๒๓', kind, 'high' if kind == 'provision' else 'low')
            self.check_order([FORMS[0]], '23', kind)
            self.check_order([FORMS[-2]], '٢٣', kind)
            self.check_order([FORMS[-1]], '２３', kind)

    @known('FLAG-40259')
    def test_capitals(self):
        for kind in ('provision', 'preamble'):
            self.check_order(FORMS[1:7], '23', kind, 'high')

    @known('FLAG-40259')
    def test_thai(self):
        self.check_order([FORMS[7]], '๒๓', 'preamble', 'high')
        self.check_order([FORMS[7]], '๒๓', 'provision', 'low')
