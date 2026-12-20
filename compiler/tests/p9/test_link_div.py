from compiler.frontends.multilang.adapter import _is_head_line


def test_linked_division():
    link = '<a name="LNK0004" href="#LNKR0004">TITRE 2.</a>'
    assert _is_head_line(link + ' - Obligations')
    assert _is_head_line(link.replace('TITRE 2', 'CHAPITRE 1er') + ' - Champ')
    assert not _is_head_line('Voir ' + link + ' - Obligations')
    assert not _is_head_line(link + ' est remplacé.')
    assert not _is_head_line(link.replace('TITRE', 'Article') + ' - Texte')
