"""List numbering restart veto (flag-yield, 17 Dec 2026). Not wired into the feeder: List numbering stays held; no pinned file changed.
Labelled seq reads (ballots, 17 Dec): YY kept 162/169 (4 of the 7 removed are restarts the readers missed), NN removed 15/30,
single-N removed 260/568; precision 22.0% -> 33.4%. Random unread seq flags: 285 of 621 removed (46%).
A repeated label y after x (same style) is only a duplicate if both lines share a parent. veto() returns a reason when the
text between them shows a new parent: a structural heading (Article, §, Section, 第N条 ...) or a higher-level label that
continues its own sequence (e.g. 'b) ... 3. a) ... b)'), which means the lower list restarted."""
import re
DIG='0123456789０１２３４５６７８９'
def num(s):
  s=s.translate(str.maketrans('０１２３４５６７８９','0123456789'))
  if s.isdigit():return int(s)
  rom='i ii iii iv v vi vii viii ix x xi xii xiii xiv xv xvi xvii xviii xix xx'.split()
  if s.lower() in rom and len(s)>1:return rom.index(s.lower())+1
  if len(s)==1 and s.isalpha():return ord(s.lower())-96
  return None
LBL=re.compile(r'(?m)^[ \t 　]*(?:#+\s*)?(\(?)([0-9]{1,3}|[０-９]{1,3}|[a-zA-Z]|[ivxIVX]{2,6})(\.|\)|(?=[　]))')
HEAD=re.compile(r'(?mi)^[ \t 　#*]*(?:art(?:icle|ículo|igo|ikel|ykuł|icolo|\.)?\s*\d|§+\s*\d|sec(?:tion|\.)\s*\d|chapter\s|part\s+[0-9ivx]+\b|rozdział|článek|členak|članak|член|статья|стаття|pasal\s+\d|điều\s+\d|bab\s+[0-9ivx]|regulation\s+\d|rule\s+\d|schedule\b|annex\b|anexo\b|annexe\b|第[一二三四五六七八九十百千〇0-9０-９]+[条章節款項])')
def style(m):
  br,x,end=m.groups();t='n' if x[0] in DIG else ('r' if len(x)>1 else ('U' if x.isupper() else 'l'));return (br,t,end)
def veto(t,a,b,token):
  """a: start of the first label's line (or the label), b: about the start of the repeated label, token: the label text."""
  xs=[m for m in LBL.finditer(t) if a-2<=m.start(2)<=a+12 and m.group(2)==token]
  first=xs[0] if xs else None
  lo=first.end() if first else a+len(token)
  ys=[m for m in LBL.finditer(t,lo) if b-12<=m.start(2)<=b+12 and m.group(2)==token]
  hi=ys[0].start() if ys else max(lo,b)
  if HEAD.search(t,lo,hi):return 'heading between'
  if first is None:return None
  S=style(first);before={}
  for m in LBL.finditer(t,0,first.start()):
    s=style(m)
    if s!=S:before[s]=num(m.group(2))
  seen=set()
  for m in LBL.finditer(t,lo,hi):
    s=style(m);n=num(m.group(2))
    if s==S or s in seen or n is None:continue
    seen.add(s)
    if s in before and n>1:return 'parent label continues'
  return None

def affirm(t,a,b,token):
  """Affirmative structure: no veto, and the same-style run reads n-1, n, n, n+1 around the pair (both neighbours present,
  no heading or parent continuation in the whole run), e.g. 1) 2) 2) 3). Returns True only on that positive evidence."""
  if veto(t,a,b,token):return False
  ms=list(LBL.finditer(t));xi=[i for i,m in enumerate(ms) if a-2<=m.start(2)<=a+12 and m.group(2)==token]
  if not xi:return False
  x=ms[xi[0]];S=style(x);n=num(token)
  if n is None:return False
  same=[m for m in ms if style(m)==S]
  j=[k for k,m in enumerate(same) if m.start()==x.start()][0]
  if j+1>=len(same) or same[j+1].group(2)!=token:return False
  left=same[j-1] if j>=1 else None;right=same[j+2] if j+2<len(same) else None
  okl=(left is not None and num(left.group(2))==n-1) or (left is None and n==1)
  okr=right is not None and num(right.group(2))==n+1
  if not (okl and okr):return False
  lo=(left or x).end();hi=right.start()
  if HEAD.search(t,lo,hi):return False
  return True
