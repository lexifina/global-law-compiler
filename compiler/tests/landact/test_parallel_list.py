from compiler.frontends.landact.closing import close_provision


def test_parallel_numbered_list():
    for right, mixed in [(('11)', '12)'), True), (('1)', '2)'), False), (('', ''), False)]:
        data = ('## § 2.\n\nLista:' + ' ' * 42 + right[0] + ' tekst;\n1) tekst;\n'
                + ' ' * 48 + right[1] + ' tekst;\n2) tekst.').encode()
        own, extra = close_provision(data, (0, len(data)))
        assert bool(extra) == mixed
        if mixed:
            assert extra[0][0] == 'mixed' and data[extra[0][1]:].startswith(b'11)')
