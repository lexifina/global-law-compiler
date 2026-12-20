"""JSON Lines permits literal Unicode line separators inside a string."""
from importlib.util import find_spec
import json
import pytest

pytestmark = pytest.mark.skipif(find_spec("compiler.frontends.repo_prov") is None, reason="requires repo_prov frontend")

@pytest.mark.parametrize('sep', ['\u2028','\u2029','\u0085',' '])
def test_unicode_packed_table(tmp_path,sep):
    from compiler.frontends.repo_prov import pack
    from glcv.bundle import Bundle
    (tmp_path/'tables').mkdir()
    (tmp_path/'blobs').mkdir()
    (tmp_path/'manifest.json').write_text('{}')
    row={'label_raw':'Art.'+sep+'12'}
    (tmp_path/'tables/node.jsonl').write_bytes((json.dumps(row,ensure_ascii=False)+'\n').encode())
    source=Bundle.load(tmp_path)
    assert source.rows('node') == [row]
    pack.pack(tmp_path,source.digest())
    assert pack.load(tmp_path).rows('node') == [row]
    assert not pack.check(tmp_path)
