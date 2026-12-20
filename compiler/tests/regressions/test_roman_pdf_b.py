"""The printed Roman numeral is part of the article label, even in all caps."""
from importlib.util import find_spec as _find_spec
from unittest import SkipTest as _SkipTest

if _find_spec("compiler.frontends.un_pdf") is None:
    raise _SkipTest("compiler.frontends.un_pdf is not integrated on this branch")

from compiler.frontends.un_pdf import adapter


def test_roman_labels():
    for word in ('ARTICLE','ARTÍCULO','ARTIGO','Article'):
        labels=[word+' '+x for x in ('I','II','III','IV','V')]
        text='\n'.join('    '+label+'\nÉtat et droit.' for label in labels).encode()
        rows=adapter.headings(text,lambda _:False)
        assert [lab for _,lab,_,_ in rows]==labels
        assert all(text[s:].startswith(lab.encode()) for s,lab,_,_ in rows)
