"""Byte-anchored preconditions for a restricted control-closure test."""
from ar_bind import sha,check,json,pathlib,sys

D='104878753da0581ee6d0286653410a034485a15436cb278501c7c59b25dc7296'
H='ca88d70d25ebaeb0617046dd371ba55529f83abde069e41fea3b528e48ba0f02'
anchors=[('scope','独立行政法人等により財務及び営業又は事業の方針を決定する機関（株主総会その他これに準ずる機関をいう。以下「意思決定機関」という。）を支配されている他の会社等'),
('population','会社、組合その他これらに準ずる事業体（外国におけるこれらに相当するものを含む。）をいう。'),('effect','以下「子会社」という。'),
('condition','この場合において、当該独立行政法人等及びその子会社又は当該独立行政法人等の子会社が、他の会社等の意思決定機関を支配している場合'),('effect','当該他の会社等も、当該独立行政法人等の子会社とみなす。'),
('scope','前項に規定する意思決定機関を支配されている会社等とは、次の各号に掲げる会社等をいう。'),('exception','ただし、財務上又は営業上若しくは事業上の関係からみて独立行政法人等から意思決定機関を支配されていないことが明らかであると認められる他の会社等は、この限りでない。'),
('exception','民事再生法（平成十一年法律第二百二十五号）の規定による再生手続開始の決定を受けた会社等、会社更生法（平成十四年法律第百五十四号）の規定による更生手続開始の決定を受けた株式会社、破産法（平成十六年法律第七十五号）の規定による破産手続開始の決定を受けた会社等その他これらに準ずる会社等であって、かつ、有効な支配従属関係が存在しないと認められる会社等を除く。以下この項において同じ。'),
('condition','の議決権の過半数を自己の計算において所有している場合における当該他の会社等'),
('condition','議決権の百分の四十以上、百分の五十以下を自己の計算において所有し、かつ、次に掲げるいずれかの要件に該当する場合'),
('condition','イ　自己の計算において所有している議決権と自己と出資、人事、資金、技術、取引等において緊密な関係があることにより自己の意思と同一の内容の議決権を行使すると認められる者及び自己の意思と同一の内容の議決権を行使することに同意している者が所有している議決権とを合わせて、他の会社等の議決権の過半数を占めていること。'),
('condition','取締役会その他これに準ずる機関の構成員の過半数を占めていること。'),('condition','決定を支配する契約等が存在すること。'),('condition','ニ　他の会社等の資金調達額（貸借対照表の負債の部に計上されているものに限る。）の総額の過半について融資（債務の保証及び担保の提供を含む。以下この号及び次条第二号ロ（２）において同じ。）を行っていること（自己と出資、人事、資金、技術、取引等において緊密な関係のある者が行う融資の額を合わせて資金調達額の総額の過半となる場合を含む。）。'),('condition','推測される事実が存在すること。'),('condition','三　独立行政法人等が、自己の計算において所有している議決権と自己と出資、人事、資金、技術、取引等において緊密な関係があることにより自己の意思と同一の内容の議決権を行使すると認められる者及び自己の意思と同一の内容の議決権を行使することに同意している者が所有している議決権とを合わせた場合（自己の計算において議決権を所有していない場合を含む。）に他の会社等の議決権の過半数を占め、かつ、前号ロからホまでに掲げるいずれかの要件に該当する場合')]

def load():
 b=pathlib.Path('JP-input').read_bytes();check(sha(b)==D,'JP');obj=json.loads(b);u=obj['raw']['323224'];s=u['source'];row,=[a for a in obj['anchors'] if a['ordinal']==323224]
 check(s['sha256']==H==sha(u['text'].encode())==row['text'] and s['provision']=='ministerial-ordinance/internal-affairs/2002/085#art:1' and s['url']=='https://laws.e-gov.go.jp/law/414M60000008085','identity')
 check(u['version']=='strong/1' and not u['fields'] and sha(json.dumps(u,ensure_ascii=False,separators=(',',':')).encode())==row['packet'],'object');return u
def sites(n,t):
 e=0
 for role,s in anchors:
  check(t.count(s)==1 and t.index(s)>=e,str((n,role)));j=t.index(s);e=j+len(s)
  i=len(t[:j].encode());k=len(t[:e].encode());check(t.encode()[i:k].decode()==s,'span')
  yield role,s,j,e,i,k

def bind():
 sys.path.insert(0,'../strong-core');import strong
 u=load()
 for role,s,l,r,b,e in sites(1,u['text']):strong.add(u,role,s,l,r,bytes=[b,e],sha256=sha(s.encode()),path='exploratory')
 check(strong.validate(u),'strong');return {1:u}
def tests(out):
 refused=stable=0
 for n,u in out.items():
  t=u['text'];base=list(sites(n,t))
  for i,(role,s,*_)in enumerate(base):
   for v in (t.replace(s,''),t+s,t.replace(s,s[:-2]+'-')):
    try:list(sites(n,v))
    except ValueError:refused+=1
    else:raise ValueError('mutation survived')
   v=t.replace(s,'\tŹ'+s);z=list(sites(n,v));check([a[1] for a in z]==[a[1]for a in base]and z[i][4]==base[i][4]+3,'stable');stable+=1
 print('refused',refused,'stable',stable)
if __name__=='__main__':
 out=bind();tests(out);print(sum(len(u['fields'])for u in out.values()))
 f=pathlib.Path('jp-fields.new');f.write_text(json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True));print(sha(f.read_bytes()));check(len(json.loads(f.read_text()))==1,'serialize');f.rename('jp-fields')
