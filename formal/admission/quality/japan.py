"""Frozen channel A. Narrow Japanese meeting fragment. Unicode scalar positions.
One eligible voting member type (including matter-specific additions where printed),
unchanging between opening and decision. Does not resolve external exceptions.
"""
import re,hashlib,json
P=r'委員(?:及び議事に関係のある(?:特別|臨時)委員)?'
F=r'(?:過半数|半数以上|三分の一以上|三分の二以上)'
H=r'(?:[一二三四五六七八九十]+人以上)'
B=r'[一-龥ァ-ヶ]{2,30}'
opening=re.compile(rf'(?P<body>{B})(?:（以下「(?P<abbr>{B})」という。）)?は、(?P<subject>(?:(?P<pop>{P})の(?P<ratio>{F})|(?P<first>{F}|{H})の(?P<people>{P})))(?P<op>(?:が出席しなければ|の出席がなければ)、(?:会議を|議事を|これを)?開(?:き、議決(?:を行う|をする|する)|く)ことができない。)')
decision=re.compile(rf'(?P<body>{B})の議事は、(?P<base>出席(?:した)?(?P<pp>{P})|(?P<pm>{P})で会議に出席したもの)の(?P<vote>{F})(?:をも[つっ]て|で)決し、(?P<tie>可否同数のときは、(?P<chair>委員長|議長|会長)の決するところによる。)')
FRAC={'過半数':('gt',1,2),'半数以上':('ge',1,2),'三分の一以上':('ge',1,3),'三分の二以上':('ge',2,3)}
def term(x):return list(FRAC[x]) if x in FRAC else ['count',1+'一二三四五六七八九十'.index(x[0])]

def read(t):
    o=list(opening.finditer(t));d=list(decision.finditer(t))
    if len(o)!=1 or len(d)!=1:return None
    o,d=o[0],d[0];pop=o['pop'] or o['people'];body=o['abbr'] or o['body']
    if body!=d['body'] or pop!=(d['pp'] or d['pm']):return None
    if not re.fullmatch(r'\s*[０-９0-9]+\s*',t[o.end():d.start()]):return None
    if o.start() and t[o.start()-1] not in ('　','\n',' '):return None
    if re.search('ただし|除く|かかわらず|特例|出席とみなす',t):return None
    out=[]
    def emit(m,k,g,v):
        i,j=m.span(g);out.append(dict(role=k,start=i,end=j,value=v))
    emit(o,'opener',0,{'name':o['body'],'alias':body,'decision_requires_opening':'議決'in o['op']})
    emit(o,'eligible','pop'if o['pop'] else 'people',pop)
    emit(o,'quorum','ratio'if o['ratio'] else 'first',term(o['ratio'] or o['first']))
    emit(d,'decider',0,body);emit(d,'basis','base',['present',pop]);emit(d,'vote','vote',term(d['vote']))
    emit(d,'equal','tie',d['chair'])
    return out

if __name__=='__main__':
    with open('ja-blind.jsonl') as f:
        for i,l in enumerate(f):
            t=json.loads(l);row=read(t)
            if row:print(i,row[0]['value']['name'],row[2]['value'],row[-2]['value'])
