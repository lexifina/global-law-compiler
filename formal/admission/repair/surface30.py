"""Text-only: emit literal nested item citations, never an interpretation."""
import re,json,gzip,hashlib,sys
from pathlib import Path
H=lambda b:hashlib.sha256(b).hexdigest()
# Parent number and child marker explicitly governed as a pair; permit untitled
# adjacency at lower precision. No ordinal word conversion or case conflation.
letters=r'[a-zA-ZçÇğĞİıöÖşŞüÜăâîșțĂÂÎȘȚа-яА-ЯёЁ]'
n=r'[1-9][0-9]{0,4}'
a=r'(?:'+letters+'{1,3}|'+n+')'
P=rf'(?P<p>{n})'; C=rf'(?P<c>{a})';W=r'[ \t\u00a0]*';J=W+r'[,;]?'+W
tr1=r'(?:inci|nci|uncu|üncü|ncı|ıncı|ncu|ncü)';tr2=r'f[ıi]kras[ıi]n[ıi]n'
patterns={
 'tr':rf'\({P}\){W}{tr2}{W}\({W}{C}{W}\){W}bend',
 'trOrd':rf'{P}{W}(?:[’\']?{tr1}|\.){W}{tr2}{W}\({C}\){W}bend',
 'ro':rf'al(?:in)?\.?{W}\({P}\){J}lit(?:era)?\.?{W}\(?{C}\)',
 'en':rf'(?:sub[- ]?)?(?:paragraph|section|regulation|article|rule|clause|point|item){W}\({P}\){W}\({C}\)',
 'it':rf'comm(?:a|i){W}{P}{J}letter(?:a|e){W}\(?{C}\)',
 'eu':rf'(?:paragraph|point|article){W}{P}{J}\({C}\)',
 'ru':rf'(?:подпункт[аеу]?|пп\.?){W}[«“\"]?{C}[»”\") ]?{W}(?:пункт[аеу]?|п\.){W}{P}',
 'bg':rf'ал\.?{W}{P}{J}(?:т\.?|точка){W}{C}',
 'nested':rf'\({P}\){W}\({C}\)',
 'pair':rf'{P}{W}\({C}\)'}

def scan(t):
 fields={}
 for kind,pt in patterns.items():
  expr=re.compile(r'(?<!\w)'+pt+(r'(?!\w)'if not kind.startswith('tr')else r'[a-zA-Zçğıöşü]*\b'),re.I)
  for m in expr.finditer(t):
   z=tuple(m.span(k)for k in ('p','c'))
   if z in fields:continue
   def anchor(k):
    s,e=m.span(k);return [s,e,H(m[k].encode())]
   fields[z]=dict(kind=kind,p=anchor('p'),c=anchor('c'),whole=anchor(0))
 return sorted(fields.values(),key=lambda r:r['whole'])
if __name__=='__main__':
 src=list(map(json.loads,gzip.open('s30.gz')));out=[]
 for r in src:
  assert set(r)=={'text','key'} and H(r['text'].encode())==r['key'];out.append(dict(key=r['key'],fields=scan(r['text'])))
 b=b''.join((json.dumps(r,sort_keys=True)+'\n').encode()for r in out)
 if sys.argv[1:]==['emit']:
  with open('read30.gz','xb')as f:f.write(gzip.compress(b,mtime=0))
 assert gzip.open('read30.gz').read()==b
 print(len(src),sum(len(r['fields'])for r in out),H(b))
