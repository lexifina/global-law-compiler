"""The identity/1 subtree preimage includes the current kind."""


def test_equal_content_different_kind():
    from compiler.ids import keys
    from glcv.checks import Index, c04_keys_consistent
    from glcv.bundle import Bundle
    content = keys.content_key('')
    nodes = []
    for i, kind in enumerate(('heading', 'paragraph'), 1):
        nodes.append(dict(kind=kind, ord=1, tree_id='t:' + str(i) * 64, segments=[], parent_key=None,
                          node_key=keys.node_key('t:' + str(i) * 64, []), content_key=content,
                          subtree_key=keys.subtree_key(content, kind, [])))
    b = Bundle({'key_spec': 'identity/1@6675c9d3df66487db15295d4ee920ee578570330'},
               {'node': nodes}, {})
    result = c04_keys_consistent(Index(b))
    assert result['ok'], result
    nodes[1]['subtree_key'] = nodes[0]['subtree_key']
    assert not c04_keys_consistent(Index(b))['ok']
