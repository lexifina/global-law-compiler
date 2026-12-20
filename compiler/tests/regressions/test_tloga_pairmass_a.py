"""A repeated printed address cannot manufacture a second unchanged leaf."""
def test_duplicate_paragraph_version_mass():
    from compiler.frontends.fmx.versions import compare
    a = dict(addr='/provision:1/paragraph:2', kind='paragraph', root=False, leaf=True,
             text='same', blank=False, span=(0,4), marks=[], own=[])
    b = dict(a, span=(5,9))
    c = compare([a], [a, b])
    assert c['nodes_same'] <= 1 and c['unchanged_leaves'] <= 1 and c['changed'] >= 1, c


def test_insertion_chain():
    from compiler.frontends.fmx.versions import tree_view
    class Index:
        def __init__(self, words):
            self.by_key = {'r':dict(node_key='r', kind='act', content_key='')}
            self.children = {'r':[dict(node_key=w, kind='paragraph', content_key=w,
                                       subtree_key=w, parent_key='r') for w in words]}
        def own_words(self, n):
            return n['content_key']
    prev = None
    for words in ('a','ab','abc'):
        prev = tree_view(Index(words), dict(root_key='r'), prev=prev)
        assert len({r['addr'] for r in prev}) == len(prev)
