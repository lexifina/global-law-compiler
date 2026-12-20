from compiler.frontends.landact.closing import close_provision


def test_detached_schedule():
    for caption in ('SCHEDULE A to By-law No. 12', 'Schedule A', 'APPENDIX “A”'):
        data = ('1. See Schedule A.\n\n                    ' + caption + '\n\nMap').encode()
        body, extra = close_provision(data, (0, len(data)))
        assert [c[0] for c in extra] == ['annex']
        assert data[slice(*body)] == b'1. See Schedule A.'


def test_reference_stays():
    for caption in ('Schedule A is amended.', 'APPENDIX A shall apply', 'as in Schedule A'):
        data = ('1. Amendments\n\n                    ' + caption).encode()
        assert not close_provision(data, (0, len(data)))[1]
