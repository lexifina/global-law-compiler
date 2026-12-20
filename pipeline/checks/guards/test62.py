"""From detect: python -m guards.test62. No live draws; 17 Dec RCs only."""
from . import loader62 as g, _parse, test_policy
from dataclasses import asdict
from unittest.mock import patch
import hashlib,json,sys
sys.path.insert(0,'../feeder')
import gate62 as gate

def test():
    old=g.ROOT/'holds.json.bak-0640';raw=old.read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='a27a7436da23ae80bee34a92ea7067e9a14e9dc4657682cf6d7c559ce3a2f7b0'
    assert asdict(g._parse(raw))==asdict(_parse(raw))
    class Fixture:
        parent=g.ROOT.parent
        def __truediv__(self,k):
            assert k=='holds.json';return old
    with patch.object(test_policy,'ROOT',Fixture()),patch.object(test_policy,'load_holds',lambda:_parse(raw)):
        test_policy.check()
    h,decide=gate.policy(); b=g.load_holds()
    assert h.digest=='490e90f6c266374b413ad8f5064844caf32471414eeca75109ec516212d08664'
    assert asdict(h)==asdict(b) and len(h.en_codes)==70 and not h.require_pin and not h.en_kinds
    assert h.kinds=={'List numbering'} and len(h.cells)==8
    assert (len(h.rounds),len(h.keys),len(h.acts))==(11,8,3)
    x=dict(batch='f9999',k='dup',cc='gb',lang='en',level='national',part='national',unit='gb',act='example',
           file='sample.pdf',tag='0'*32+':7:14',a=7,b=14,pinned=False)
    n=0
    def case(want,t='Before the the usual interval.',**y):
        nonlocal n
        a=decide(dict(x,**y),t,h);c=g.decide(dict(x,**y),t,b)
        assert a==c==('keep' if want=='clear' else 'drop',want),(n,a,c,want)
        n+=1
    case('clear');case('clear',file='example.xml');case('clear',file='x.unknown')
    case('margin:split','Before the\nthe interval.')
    case('margin:split','Before the\nthe interval.',file='x.html',quality='OCR')
    case('clear','Before the\nthe interval.',file='x.html')
    case('policy:metadata',file='');case('policy:batch',batch='')
    case('policy:kind',k='seq');case('policy:language',lang='ar-EG')
    case('brackets:ocr',k='par',quality='ocr');case('clear',k='par')
    case('brackets:letter','(hat',k='par',a=0,b=1)
    case('clear','During 2026 an interval.',a=7,b=11,k='num')
    case('gazette:masthead','OFFICIAL GAZETTE  2026',a=18,b=22,k='num')
    case('references:continuation','It shall remain in force.',k='eu')
    case('clear','The rule applies.',k='eu')
    for v in h.rounds:case('policy:round',batch=v)
    for v in h.keys:case('policy:reserved',key=v)
    for cc,a in h.acts:case('policy:source-act',cc=cc,act=a)
    for fp in h.fps:case('policy:provision',fp=fp)
    for clip in h.clips:case('policy:finding',cliphash=clip)
    for fam,l,lvl in h.cells:
        k=next(k for k,v in g.KINDS.items() if g._FAMILY[v]==fam)
        case('policy:kind' if k=='seq' else 'policy:cell',lang=l,level=lvl,k=k)
    print('All policy fields agree; new policy decisions and expected reasons:',n)
    for mode in ['duplicate','missing','wrong guard','no reason','bad owner','wrong screen']:
        doc=json.loads((g.ROOT/'holds.json').read_bytes());rows=doc['holds']
        r=next(v for v in rows if v['rule'].startswith('english-kind '))
        if mode=='duplicate':rows.append(dict(r,rule=r['rule']+' '))
        if mode=='missing':rows.remove(r)
        if mode=='wrong guard':r['guard']='margin'
        if mode=='no reason':r.pop('opened_why')
        if mode=='bad owner':doc['owner_note']=None
        if mode=='wrong screen':next(v for v in rows if v['rule']=='screen "Punctuation"')['guard']='margin'
        try:g._parse(json.dumps(doc).encode())
        except ValueError:continue
        raise AssertionError(mode)
    print('loader62 rejected six malformed variants')
if __name__=='__main__':test()
