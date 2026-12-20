from compiler.frontends.landact.adapter import layout


def test_caption_before_section():
    lines, _, _, chunks, _ = layout(
        'ENACTED by the Legislature.\n\nShort title and commencement\n\n## Section 1.\n\n'
        'This Ordinance may be cited as the\nTest Ordinance.\n\n'
        'Issue of funds\nfrom the Fund\n\n## Section 2.\n\nThe issue is authorised.\n\n'
        '## Section 3.\n\nA final sentence.')
    sections = [c for c in chunks if c['path'][0].startswith('sec:')]
    first, second, third = sections
    assert lines[first['a']] == 'Short title and commencement'
    assert lines[second['a']] == 'Issue of funds' and first['b'] <= second['a']
    assert 'caption' not in third
