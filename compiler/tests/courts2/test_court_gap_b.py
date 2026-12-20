"""A trailing newline must not leave the last words under the root."""


def test_gap_removes_nonblank_suffix():
    from compiler.tests.courts2.test_ids import rec, TEXTS, R
    from compiler.frontends.courts2 import b1
    from glcv.checks import Index, c03_replay
    missed = []
    for court in b1.COURTS3:
        for tail in ('', '\n'):
            words = TEXTS[court].rstrip() + '\n\nLast eight bytes of some longer nonblank text here' + tail
            b, _ = R.build_shard(court, [rec(court, court, words)], 'plant')
            assert c03_replay(Index(b))['ok']
            b1.m_silent_gap(b)
            if c03_replay(Index(b))['ok']:
                missed.append((court, tail))
    assert not missed


def test_gap_keeps_utf8_and_cuts_entire_chain():
    from compiler.tests.courts2.test_ids import rec, TEXTS, R
    from compiler.frontends.courts2 import b1
    from glcv.checks import Index, c03_replay
    for court in b1.COURTS3:
        words = TEXTS[court].rstrip() + '\n\nLast line of the text ends with 字字字\r\n\n'
        b, _ = R.build_shard(court, [rec(court, court, words)], 'plant')
        assert c03_replay(Index(b))['ok']
        b1.m_silent_gap(b)
        root = Index(b).by_key[b.rows('tree')[0]['root_key']]
        th, _, end = root['segments'][-1][:3]
        assert b.blobs[th][end:].decode().strip()
        for n in b.rows('node'):
            for _, s, e, *_ in n['segments']:
                assert e <= end
                b.blobs[th][s:e].decode()
        assert not c03_replay(Index(b))['ok']
