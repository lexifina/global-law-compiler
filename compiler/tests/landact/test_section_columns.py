from compiler.frontends.landact.closing import close_provision


def test_aligned_adjacent_sections():
    for second, column, mixed in [('§ 4.', 61, True), ('§ 5.', 61, False),
                                  ('§ 4.', 80, False), ('', 61, False)]:
        data = ('## § 2.\n\nPierwsza część'.ljust(23) + ' ' * 47 + '§ 3. Wykonanie uchwały\n'
                + 'Dalszy ciąg tekstu.\n' + 'Druga część'.ljust(column) + second + ' Koniec.').encode()
        own, extra = close_provision(data, (0, len(data)))
        assert bool(extra) == mixed
        if mixed:
            assert extra[0][0] == 'mixed'
            assert extra[0][1] == data.index('§ 3.'.encode())
            assert own[1] <= extra[0][1]
