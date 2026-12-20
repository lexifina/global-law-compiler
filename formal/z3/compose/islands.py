"""Population diagnostic PT/OE; held text only, not evidence of an error.
Re-read held words on each application; only edits to named numbers allowed here.
"""
import copy, json, re, hashlib
from pathlib import Path
H=lambda b:hashlib.sha256(b).hexdigest()
PIN='0eb328601b7f803f46f0c8838a4ec08e2b55cb498490f587285fcd1c88237fde'
PATH=Path('review9/2024_11.json')
ords={'quinto':5,'sexto':6,'sétimo':7,'oitavo':8,'nono':9,'décimo':10,'vigésimo':20}

def read(r):
 root=copy.deepcopy(r);spans={};val={}
 def clause(i,art,tag,rx,nums=(),orig=()):
  p=r['pp'][i];t=p['text'];b=t.encode()
  assert p['path']==['art:'+str(art)] and p['prov_id']==r['act_id']+'#art:'+str(art)
  ms=list(re.finditer(rx,t,re.M));assert len(ms)==1,(rx,len(ms));m=ms[0]
  def span(a,c):
   j,k=len(t[:a].encode()),len(t[:c].encode());piece=b[j:k]
   return dict(start=j,end=k,sha256=H(piece),words=piece.decode())
  spans[tag]=dict(pp=i,clause=p['prov_id'],text=H(b),**span(*m.span()))
  assert len(nums)==len(orig)==len(m.groups())
  for j,key in reversed(list(enumerate(nums,1))):
   a,c=m.span(j);s=m[j];val[key]=int(s) if s.isdecimal() else ords[s]
   spans[tag+':'+key]=dict(pp=i,clause=p['prov_id'],text=H(b),**span(a,c))
   x=root['pp'][i];x['text']=x['text'][:a]+orig[j-1]+x['text'][c:]
  return m[0]
 # relation & locations. Preserve parallel count and ordering of territorial classes.
 clause(20,33,'territory',r'^a\) A região Norte[\s\S]+?e\) Região Açores\.$')
 names=re.findall(r'^[a-e]\) A região (\w+),',spans['territory']['words'],re.M)
 assert names==['Norte','Centro','Sul','Madeira','Açores']
 districts=[re.split(r', | e ',l)for l in re.findall(r'^[abc]\) Região \w+: ([^;]+);',spans['territory']['words'],re.M)]
 assert len(districts)==len(names)-2
 clause(21,34,'islands',r'^2 - No território .*\n3 - No território .*')
 clause(26,39,'assembly',r'^a\) ([1-9][0-9]*) membros eleitos em lista .*',('seats',),('72',))
 clause(45,69,'balance',r'^4 - As listas .*não seja inferior a ([1-9][0-9]?) %, salvo se .* inferior a ([1-9][0-9]?) % ou tal seja manifestamente inaplicável\.$',('min','trigger'),('40','20'))
 clause(47,72,'allocation',r'^4 - Dos ([1-9][0-9]*) membros a eleger .*pelo método de Hondt .*',('allot',),('72',))
 clause(47,72,'origins',r'^5 - Sem prejuízo .*Açores e da Madeira .*distrital e insular.*igual\.$')
 clause(47,72,'extras',r'^11 - Nas candidaturas .*à exceção da assembleia de representantes, que não pode ultrapassar um (\w+)\.$',('frac',),('décimo',))
 assert H(json.dumps(root,ensure_ascii=False,sort_keys=True).encode())==PIN, 'open: text mismatch'
 assert val['seats']==val['allot'], 'open: different seat bases'
 return dict(values=val,names=names,districts=districts,spans=spans,record=H(json.dumps(r,ensure_ascii=False,sort_keys=True).encode()))

if __name__=='__main__':
 import sys
 print(json.dumps(read(json.load(open(sys.argv[1] if len(sys.argv)>1 else PATH))),ensure_ascii=False))
