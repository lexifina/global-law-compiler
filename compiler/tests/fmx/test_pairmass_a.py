"""A repeated printed address cannot manufacture a second unchanged leaf."""
def test_duplicate_paragraph_version_mass():
    from compiler.frontends.fmx.versions import compare
    a = dict(addr='/provision:1/paragraph:2', kind='paragraph', root=False, leaf=True,
             text='same', blank=False, span=(0,4), marks=[], own=[])
    b = dict(a, span=(5,9))
    c = compare([a], [a, b])
    assert c['nodes_same'] <= 1 and c['unchanged_leaves'] <= 1 and c['changed'] >= 1, c


def test_distinct_node_and_leaf_capacity():
    from compiler.frontends.fmx.versions import compare
    a = dict(addr='/paragraph:2', kind='paragraph', root=False, leaf=True,
             text='same', blank=False, span=(0, 4), marks=[], own=[])
    b = dict(a, span=(5, 9))
    c = compare([a, b], [a, b])
    assert (c['nodes_same'], c['unchanged_leaves'], c['changed']) == (2, 2, 0)
    c = compare([a, dict(b, leaf=False)], [a, b])
    assert (c['nodes_same'], c['unchanged_leaves'], c['changed']) == (2, 1, 1)


class _ChainIx:
    """Stub index: one root with unlabelled paragraph children, one per letter."""
    def __init__(self, words):
        self.by_key = {'r': dict(node_key='r', kind='act', content_key='')}
        self.children = {'r': [dict(node_key=w, kind='paragraph', content_key=w, subtree_key=w, parent_key='r')
                               for w in words]}

    def own_words(self, n):
        return n['content_key']


def test_insertion_chain():
    """FLAG-10173: a -> ab -> abc through repeated prev reuse keeps every sibling's step distinct."""
    from compiler.frontends.fmx.versions import tree_view
    prev, seen = None, {}
    for words in ('a', 'ab', 'abc'):
        prev = tree_view(_ChainIx(words), dict(root_key='r'), prev=prev)
        addrs = [r['addr'] for r in prev]
        assert len(set(addrs)) == len(addrs), addrs
        for r in prev:
            if r['node'] in seen:
                assert seen[r['node']] == r['addr'], (r['node'], seen[r['node']], r['addr'])
            seen[r['node']] = r['addr']
    assert seen == {'r': '', 'a': '/paragraph:#1', 'b': '/paragraph:+1', 'c': '/paragraph:+2'}, seen


def test_fresh_step_skips_old_address_after_deletion():
    """ab -> b -> bc: the new sibling may not take a's old step (+n is never reused under one parent)."""
    from compiler.frontends.fmx.versions import tree_view
    v1 = tree_view(_ChainIx('ab'), dict(root_key='r'))
    v2 = tree_view(_ChainIx('b'), dict(root_key='r'), prev=v1)
    v3 = tree_view(_ChainIx('bc'), dict(root_key='r'), prev=v2)
    a = {r['node']: r['addr'] for r in v3}
    assert a['b'] == '/paragraph:#2' and a['c'] not in ('/paragraph:#1', '/paragraph:#2'), a


class _LabIx:
    """Stub index: root with two annexes both labelled ANNEX III, each with one unlabelled heading."""
    def __init__(self, extra=False):
        k = lambda n, lab=None, kind='annex', p='r': dict(node_key=n, kind=kind, content_key=n, subtree_key=n,
                                                          parent_key=p, label_raw=lab)
        self.by_key = {'r': dict(node_key='r', kind='act', content_key='')}
        self.children = {'r': [k('x', 'ANNEX III'), k('y', 'ANNEX III')],
                         'x': [k('hx', kind='heading', p='x')], 'y': [k('hy', kind='heading', p='y')]}
        if extra:
            self.children['y'].append(k('py', kind='heading', p='y'))

    def own_words(self, n):
        return n['content_key']


def test_repeated_label_siblings_keep_distinct_addresses():
    """Two siblings printed with the same label get kind:label and kind:label~2; views chain without collision."""
    from compiler.frontends.fmx.versions import tree_view
    v1 = tree_view(_LabIx(), dict(root_key='r'))
    a1 = {r['node']: r['addr'] for r in v1}
    assert a1['x'] == '/annex:iii' and a1['y'] == '/annex:iii~2', a1
    assert a1['hx'] == '/annex:iii/heading:#1' and a1['hy'] == '/annex:iii~2/heading:#1', a1
    v2 = tree_view(_LabIx(extra=True), dict(root_key='r'), prev=v1)
    a2 = {r['node']: r['addr'] for r in v2}
    assert a2['hy'] == a1['hy'] and a2['py'] == '/annex:iii~2/heading:+1', a2
