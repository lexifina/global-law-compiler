"""Single-coverage needs a tree-wide check, including headings."""
import hashlib,json
from importlib.util import find_spec as _find_spec
from unittest import SkipTest as _SkipTest

if _find_spec("compiler.frontends.taxast") is None:
    raise _SkipTest("compiler.frontends.taxast is not integrated on this branch")

from compiler.frontends.taxast import importer

def test_heading_overlap():
    raw=b"Art 1"
    nodes=[dict(id=k,kind="section",parent=None,num="1",title="Art",text=raw.decode(),text_sha1=hashlib.sha1(raw).hexdigest(),span=dict(start=0,end=len(raw)),repealed=False,in_force_from=None,amended_by=[],refs=[]) for k in ["A"]]
    doc=dict(format="taxast/1",cc="ZZ",act="A",source=dict(file="s",sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw)),nodes=nodes)
    try:
        out=importer.import_tree(json.dumps(doc).encode(),"zz/a.json","v",raw)
    except importer.IntegrityError:
        return
    assert sum(1 for r in out["nodes"] if r["quality"]=="ok" for s in r["segments"] if s[-1]=="own")<=1
