"""Profile titles need independent evidence before promotion."""
import hashlib,json,pytest
from importlib.util import find_spec as _find_spec
from unittest import SkipTest as _SkipTest

if _find_spec("compiler.frontends.taxast") is None:
    raise _SkipTest("compiler.frontends.taxast is not integrated on this branch")

from compiler.frontends.taxast import importer, spans

@pytest.mark.parametrize("title",["Not printed here", "Invalid \ufffd"])
def test_unproved_title(title):
    raw=b"Art 1"
    n=dict(id="A",kind="section",parent=None,num="1",title=title,text=raw.decode(),text_sha1=hashlib.sha1(raw).hexdigest(),span=dict(start=0,end=len(raw)),repealed=False,in_force_from=None,amended_by=[],refs=[])
    doc=dict(format="taxast/1",cc="ZZ",act="A",source=dict(file="s",sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw)),nodes=[n])
    try:
        out=importer.import_tree(json.dumps(doc).encode(),"zz/a.json","v",raw)
    except importer.IntegrityError:
        return
    assert not any(r["kind"]=="heading" and r["quality"]=="ok" for r in out["nodes"])

@pytest.mark.parametrize("text",["a | <5%> | b", "a | <x and y> | b", "a | <rate> | b"])
def test_cell_text(text):
    assert spans.check(text,"a b") not in spans.EXACT
