# List numbering restart veto tests (flag-yield, 17 Dec 2026). From work/detect: python -m pytest -q -p no:cacheprovider guards/test_list_restart.py
try:
  from guards.list_restart import veto
except ImportError:
  from list_restart import veto
def pair(t,tok,nth=(0,1)):
  import re
  idx=[m.start() for m in re.finditer(r'(?m)^[ \t\u3000]*\(?'+re.escape(tok),t)]
  return idx[nth[0]],idx[nth[1]]
def check(t,tok):
  a,b=pair(t,tok);b=t.index(tok,b);return veto(t,a,b,tok)
def test_restart_after_parent_label():
  t="2. Le conseil statue.\na) Sur les questions.\nb) Sur les autres questions.\n3. a) Chaque pays dispose d'une voix.\nb) La moitié constitue le quorum."
  assert check(t,'b')=='parent label continues'
def test_restart_after_article_heading():
  t="Article 34. — a) Le paragraphe est modifié.\nb) Le terme est remplacé.\nArticle 35. — a) Le paragraphe III est complété.\nb) Les acomptes sont dus."
  assert check(t,'b')=='heading between'
def test_japanese_unnumbered_first_paragraph():
  t="第一条　この規則は施行する。\n２　前項の規定は適用しない。\n第二条　市長は定める。\n２　前項の場合において準用する。"
  assert check(t,'２')=='heading between'
def test_markdown_heading_between():
  t="(1) Text.\n(2) No business shall be transacted.\n## Section 8.\n(1) As soon as a quorum is present.\n(2) The Chairman shall preside."
  assert check(t,'(2)'.strip('()')) is not None
def test_real_duplicate_with_children_kept():
  t="(2) Meldeplikt gjelder.\n(3) Følgende omfattes ikke:\na) overføring av lån\nb) lån som overføres\n(3) Bestemmelsene gjelder tilsvarende.\n(4) Departementet kan gi forskrift."
  assert check(t,'3') is None
def test_adjacent_duplicate_kept():
  t="(g) specific rules concerning data;\n(h) specific rules on consumers;\n(h) restrictions on transmission;\n(i) other matters."
  assert check(t,'h') is None
def test_polish_nested_kept():
  t="5) budowę sieci;\n6) zagospodarowanie wód:\na) ułatwiających przesiąkanie,\nb) spowalniających odpływ,\n6) dla terenów osuwisk."
  assert check(t,'6') is None
def test_inline_section_reference_is_not_heading():
  t="(3) Text.\n(4) Section 85(5) has effect as if amended.\n(4) Section 85(7) has effect.\n(5) End."
  assert check(t,'4') is None
