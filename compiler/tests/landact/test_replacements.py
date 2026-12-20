from compiler.tests.landact.test_adapter import bundle, rec


def addresses(cc, body):
    text = ('# Lei\n\n' + body).encode()
    b, _ = bundle([(rec('lei', '2:' + cc + '-laws'), text)])
    return [n['ext']['path'][0] for n in b.rows('node') if n['kind'] == 'provision']


def test_inserted_chapter():
    s = ('Art. 1º A Lei passa a vigorar acrescida do seguinte Capítulo IX:\n\n'
         '“CAPÍTULO IX\n\nDOS TERMOS\n\nArt. 19-X. Os termos.\n\nArt. 19-Y. As despesas.\n\n'
         '§ 1º A forma.\n\nArt. 19-Z. (VETADO).”\n\nArt. 2º Esta Lei entra em vigor.')
    assert addresses('br', s) == ['art:1', 'art:2']


def test_listed_changes_lost_final_guillemet():
    s = ('Artigo 1.º\nAlterações\nOs artigos 2.º, 4.º e 8.º passam a ter a seguinte redação:\n'
         '«Artigo 2.º\n[...]\nO «Balcão» abre.\nArtigo 4.º\n[...]\nArtigo 4.º-A\nTexto.\n'
         'Artigo 8.º\nO pedido.\nArtigo 2.º\nAditamentos\nSão aditados dois artigos.\n'
         'Artigo 3.º\nEntrada em vigor\nNo dia seguinte.')
    assert addresses('pt', s) == ['art:1', 'art:2', 'art:3']


def test_unrelated_repetition():
    s = ('Art. 1º O nome é “Conselho”.\n\nArt. 1º O novo nome.\n\nArt. 2º O prazo.')
    assert addresses('br', s) == ['art:1', 'art:1', 'art:2']
