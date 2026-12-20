"""A derived PDF should retain its parent-volume witness."""
import json
from importlib.util import find_spec as _find_spec
from unittest import SkipTest as _SkipTest

if _find_spec("compiler.frontends.un_pdf") is None:
    raise _SkipTest("compiler.frontends.un_pdf is not integrated on this branch")

from compiler.frontends.un_pdf import adapter as a


def test_parent_volume():
    ds = dict(url='https://example.invalid/volume.pdf', source_sha256='d'*64,
              pdf_page_from=41, pdf_page_to=516)
    out = {}
    a._source(out, dict(path='sample.pdf', document_source=ds), b'pdf',
              lambda t, r: out.setdefault(t, []).append(r))
    witness = json.dumps(out['acquisition'])
    assert all(str(ds[k]) in witness for k in ds)
