import json,re,hashlib
from num2 import compare
from gaps import gap
F={d['id']:d for d in map(json.loads,open('core.jsonl')) if d['id'].startswith('crc/10/')}
pattern={'hu':'9. Cikk 1. bekezdése','it':"paragrafo 1 dell'articolo 9",'al':'paragrafit 1 të nenit 9','ch':'Artikel 9 Absatz 1','br':'parágrafo 2 do Artigo 9','ar':'párrafo 2 del artículo 9','cr':'párrafo 2 del artículo 9','en':'article 9, paragraph 2'}
R={}
def span(k,t):
 m=list(re.finditer(re.escape(pattern[k]).replace(r'\ ',r'\s+'),t,re.I))[-1];assert m.start()>len(t)*.45;return dict(sha256=hashlib.sha256(t.encode()).hexdigest(),a=m.start(),b=m.end(),words=m.group())
assert len(F)==7 and len({d['a']['text'] for d in F.values()})==1
for k,d in F.items():
 c=d['cc'];a,b=[d[f]['text'] for f in 'ab'];r=span(c,b);r['act']=d['b']['act'];r['flagged']=bool(compare(a,b) or gap(a,b));R[c]=r
R['en']=span('en',a);print('matches',[(k,v.get('flagged'),v['a'],v['b']) for k,v in R.items()]);json.dump(R,open('crcgroup.json','w'),ensure_ascii=False)
