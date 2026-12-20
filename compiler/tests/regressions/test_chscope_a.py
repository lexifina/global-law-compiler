"""A missing translation must not alias a different sequence."""

def test_second_sequence_asymmetric_languages():
    from compiler.frontends.multilang.ch_labels import act_keys
    files = ['art-001.md', '1-art_1.md', 'fr/1-art_1.md']
    rows = act_keys('101', files, '', {f: '# Art. 1' for f in files})
    keys = {r['file']: r['key'] for r in rows}
    assert keys[files[1]] == keys[files[2]] != keys[files[0]], keys
