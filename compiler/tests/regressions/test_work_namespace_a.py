"""Tree identity includes work even where two instruments have the same text."""
import pytest
from importlib.util import find_spec
import unittest


@unittest.skipUnless(find_spec('glcv') and find_spec('compiler.ids'), 'requires harness and identity')
class WorkNamespace(unittest.TestCase):
    def test_shared_rendition(self):
        from glcv.bundle import Bundle
        from glcv import checks
        from compiler.ids import keys as K
        spec = {name: '1' * 64 for name in K.BUILD_SPEC_FIELDS}
        rendition = 'm:' + '2' * 64

        def row(work):
            return dict(work=work, rendition=rendition,
                        build_spec=dict(expression='current', digests=spec),
                        tree_id=K.tree_key(work, 'current', rendition, spec))

        trees = [row('leg:a'), row('leg:b')]
        b = Bundle(manifest={'key_spec': 'identity/1'}, tables={'tree': trees})

        def check():
            return checks.c04_keys_consistent(checks.Index(b))['ok']

        self.assertNotEqual(trees[0]['tree_id'], trees[1]['tree_id'])
        self.assertTrue(check(), 'distinct work is a different input')
        trees[1]['work'] = trees[0]['work']
        self.assertFalse(check(), 'same inputs cannot have two tree IDs')


@pytest.mark.skipif(not (find_spec("glcv") and find_spec("compiler.ids")), reason="requires harness and identity")
@pytest.mark.parametrize("field", ['schema', 'adapter', 'rules', 'labels'])
@pytest.mark.xfail(reason="FLAG-10224", raises=AssertionError, strict=False)
def test_conflicting_build_digests(field):
    from glcv.bundle import Bundle
    from glcv import checks
    from compiler.ids import keys as K
    spec = {name: "1" * 64 for name in K.BUILD_SPEC_FIELDS}
    rendition = "m:" + "2" * 64
    bs = dict(expression="current", digests=spec)
    tree = dict(work="leg:a", rendition=rendition, build_spec=bs,
                tree_id=K.tree_key("leg:a", "current", rendition, spec))
    b = Bundle(manifest={"key_spec": "identity/1"}, tables={"tree": [tree]})

    def check():
        return checks.c04_keys_consistent(checks.Index(b))["ok"]

    if not check():
        pytest.fail("clean identity rejected")
    bs[field] = "0" * 64
    assert not check(), "contradictory digest at two supported locations"
