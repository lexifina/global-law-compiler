"""Two publication writers and an incomplete durable binding snapshot."""
from compiler.ids.canon import IdentityError
from compiler.frontends.courts2.common import Minter


def test_stale_writer(tmp_path):
    path = str(tmp_path / 'r')
    a, b = Minter(path), Minter(path)
    key = 'br-tst/1'
    first = a.work_expr(key)
    try:
        assert b.work_expr(key) == first
    except (IdentityError, ValueError):
        pass
    assert Minter(path).work_expr(key) == first


def test_suffix_loss(tmp_path):
    path = str(tmp_path / 'r')
    m = Minter(path)
    m.work_expr('hr-vsrh/a')
    before = m.work_expr('tr-danistay/b')
    f = tmp_path / 'r.bind.jsonl'
    f.write_bytes(f.read_bytes().splitlines(keepends=True)[0])
    try:
        assert Minter(path).work_expr('tr-danistay/b') == before
    except (IdentityError, ValueError):
        pass
