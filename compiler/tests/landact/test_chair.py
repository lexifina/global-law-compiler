from compiler.frontends.landact.closing import close_provision


def test_office_at_right_margin():
    for indent, suffix, expected in [(32, '', True), (0, '', False), (32, ' wykonuje zadania.', False)]:
        data = ('## § 11.\n\nTekst.\n' + ' ' * indent + 'Przewodniczący Rady Gminy' + suffix + '\nSignature').encode()
        own, extra = close_provision(data, (0, len(data)))
        assert bool(extra) == expected
        if expected:
            assert extra[0][0] == 'trailing' and data[:own[1]].endswith(b'Tekst.')
