"""FLAG-20287: corroborated inline sibling starts are not duplicate labels."""
import hashlib
import unittest

try:
    from compiler.tests.shared.absorb import scan_tree
except ModuleNotFoundError as exc:
    if exc.name not in ('compiler.tests', 'compiler.tests.shared', 'compiler.tests.shared.absorb'):
        raise
    raise unittest.SkipTest('needs shared absorption screen') from exc


class Buried(unittest.TestCase):
    def screen(self, body):
        data = body.encode()
        sha = hashlib.sha256(data).hexdigest()
        base = dict(tree_id='t', segments=[[sha, 0, len(data)]])
        rows = [dict(base, kind='decision', node_key='r'),
                dict(base, kind='paragraph', parent_key='r', node_key='p')]
        return [h.offset for h in scan_tree(rows, {sha: data}.get) if h.cls != 'dup_label']

    def test_gazette(self):
        self.assertFalse(self.screen('维持原判第一、二、三项。'))
        first = '（三）“例。”'
        self.assertIn(len(first.encode()), self.screen(first + '（四）例。'))

    def test_caption(self):
        self.assertFalse(self.screen('See paragraph 3.'))
        first = 'Procedural Background '
        self.assertIn(len(first.encode()), self.screen(first + '3. The hearing began.'))
