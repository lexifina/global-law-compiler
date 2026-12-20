from compiler.frontends.repoact.adapter import layout, _kind


def test_display_sections_and_approval():
    text = ('## An Act\n\nTo provide.\n\nOct. 1, 1994\n\n[H.R. 1]\n\n## PURPOSE.\n\n'
            'This section applies.\n\n## REFERENCES.\n\nReferences apply.\n\nApproved October 1, 1994.')
    cs = layout(text)[4]
    assert [(c['a'], _kind(c['path'])) for c in cs] == [
        (0, 'preamble'), (8, 'provision'), (12, 'provision'), (16, 'furniture')]
    assert len(layout(text.replace('[H.R. 1]', 'Example'))[4]) == 1
