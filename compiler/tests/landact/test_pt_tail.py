from compiler.frontends.landact.closing import close_provision


def test_date_office_and_publication_id():
    head = 'Artigo 21\nEntrada em vigor.'.encode()
    date = b'\n\n24 de junho de 2026. - A Diretora, X.'
    code = b'\n\n123456789'
    for tail in (date, date + code, b'\n\n24 de junho de 2026.' + code, date + code + b'\nMore.'):
        data = head + tail
        own, pieces = close_provision(data, (0, len(data)))
        if tail == date + code:
            assert own == (0, len(head))
            assert pieces == [('trailing', len(head) + 2, len(data), {})]
        else:
            assert not pieces
