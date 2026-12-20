import re,hashlib
H=lambda b:hashlib.sha256(b).hexdigest()
N='[一二三四五六七八九十百千]+'
R={'jp':rf'第({N})条((?:の{N})*)','tw':r'第\s*(\d+)(?:-(\d+))?\s*條(之\d+)?','kr':r'제(\d+)조(의\d+)?'}
D={'jp':r'\s*削除','kr':r'\s*삭제(?:\s*<[. 0-9]+>)?','tw':'（刪除）'}
def num(n):
 if n.isdigit():return str(int(n))
 a=b=0
 for c in n:
  if c in '十百千':a+=(b or 1)*10**(' 十百千'.index(c));b=0
  else:b='〇一二三四五六七八九'.index(c)
 return str(a+b)
def tag(m):return '-'.join(num(n) for s in m.groups() if s for n in re.split('[の의之]',s) if n)
def deleted(c,id,t):
 if not re.fullmatch('[0-9]+(-[0-9]+)*',id):return False
 if c=='tw':return t==D[c]
 m=re.fullmatch(R[c]+D[c],t)
 return m and tag(m)==id
def refs(c,t):
 for m in re.finditer(R[c],t):
  if m.start()==0 and c!='tw':continue
  yield tag(m),m[0],m.start()
R['tw']=rf'第\s*({N}|\d+)(?:-(\d+))?\s*條(之(?:{N}|\d+))?'
def direct(c,t,b,w):
 l=t[:b];r=t[b+len(w):];cl=re.split('[。\n]|\\. ',l)[-1]
 if c=='kr':return (not re.search('법|령|규칙|규정」|」|같은|지침|기준|협약|조례|조약|고시|세칙|부터|내지',cl) and re.search(r'(?:^|[은는이가을를의여서면한에고로와과도다)]|[①-⑳])\s*$',cl) and re.match(r'(?:제\d+항|제\d+호|에\s*(?:따|의|규)|를|을|의 규정)',r))
 if c=='jp':return (not re.search('法|令|規則|条約|規程|同条|告示|」|基準|乃至|から',cl) and re.search(r'(?:^|[はにをがでとるしのて、。　])$',cl) and re.match('(?:第|に|の規定|を)',r))
 return re.search('依本法$|依本辦法$|依本條例$|依$|違反$',cl) and not re.search('法第|規則第|辦法第|條例第',cl)
def selected(c,a,i,t):
 if re.search('改正前|従前|沿革|経過措置|旧法|삭제되|종전|개정 전|이전의|修正前|原第|의정서|歲入',t):return
 if c=='tw' and not a.startswith('law/'):return
 if c=='jp' and re.search('法|令|規則|告示|条約|除く|」',t):return
 for n,w,b in refs(c,t):
  if direct(c,t,b,w) and t.count(w)==1 and i!=a+'#art:'+n:yield n,w
