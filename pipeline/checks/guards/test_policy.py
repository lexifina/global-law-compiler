"""Offline. Run from detect: python -m guards.test_policy. No reader calls."""
from . import load_holds,decide,origin,brackets,margin,gazette,references,_parse,ROOT
from dataclasses import FrozenInstanceError
import json,hashlib,re,ast

def check():
    h=load_holds();p=(ROOT/'holds.json').read_bytes();n=0
    assert h.digest==hashlib.sha256(p).hexdigest()
    assert len(h.acts)==3 and len(h.keys)>=8 and len(h.cells)==8
    assert {'f%04d'%i for i in (11,37,45,46,53,54,58,59,62,68,69)}<=h.rounds
    assert {'List numbering','Dead references','Punctuation'}<=h.kinds
    try:h.rounds=set()
    except FrozenInstanceError:pass
    else:raise AssertionError('mutable')
    seed=re.search(r'self.val=(\{[^\n]+?\});',(ROOT.parent.parent/'feeder/draw.py').read_text())
    if seed:assert ast.literal_eval(seed[1])<=h.keys
    t='Before the the usual interval.'
    x=dict(batch='f9999',k='dup',cc='gb',lang='en',level='national',part='national',unit='gb',act='example',
           file='main.xml',tag='0'*32+':7:14',a=7,b=14,pinned=True)
    def case(want,**over):
        nonlocal n
        result=decide(dict(x,**over),t,h)
        assert result[0]==('keep' if want=='clear' else 'drop') and result[1]==want,(n,result)
        n+=1
    case('clear');case('clear',k='other');case('clear',k='gap')
    case('clear',k='num',lang='de',cc='de',unit='de',pinned=False)
    case('policy:batch',batch='')
    for v in h.rounds:case('policy:round',batch=v)
    for v in ['par','seq','eu','dead','xref','bands']:case('policy:kind',k=v)
    for v in h.keys:case('policy:reserved',key=v)
    for cc,a in h.acts:case('policy:source-act',cc=cc,act=a)
    for fp in h.fps:
        for fld in ['fp','pos','tag']:case('policy:provision',**{fld:fp})
    for clip in h.clips:case('policy:finding',cliphash=clip)
    for v in ('ar','ar-EG'):case('policy:language',lang=v)
    for op in [dict(pinned=False),dict(file='one.pdf.md'),dict(part='other'),dict(unit='au'),dict(quality='OCR'),dict(url='https://invalid.invalid/a.PDF'),dict(lang='fr',pinned=False),dict(lang='en_US',cc='fr',pinned=False)]:
        case('policy:english-source',**op)
    case('policy:english-kind',k='num');case('policy:cell',cc='fr',lang='fr',level='secondary',k='num')
    case('policy:kind-mismatch',kind='Wording');case('policy:metadata',file='');case('policy:missing-locator',tag='')
    for op in ['unrecognized "flag"','kind "not a kind"','stop {}','round "f11"']:
        doc=json.loads(p);doc['holds'][0]['rule']=op
        try:_parse(json.dumps(doc).encode())
        except ValueError:n+=1
        else:raise AssertionError('accepted invalid policy')
    print('policy checks (cases plus invalid policies)',n)
    assert origin({'file':'book.xml'})=='digital' and origin({'file':'scan.OCR.xml'})=='ocr'
    assert origin({'source':'pdf','file':'book.html'})=='pdf' and origin({})=='unknown'
    assert margin(dict(x,file='abc.pdf'),t)[0]=='keep'
    for sep in ['\n','\r','\t','   ','\u2028',' | ',' side note ',' PAGE 24 ']:
        s=t.replace('the the','the'+sep+'the');z=dict(x,file='abc.pdf',b=13+len(sep))
        assert margin(z,s)[0]=='drop' and margin(x,s)[0]=='keep'
    for text in ['(hat ','(aw ','(or ']:
        assert brackets(dict(k='par',lang='en',a=0,b=1),text)[0]=='drop'
    assert brackets(dict(k='par',file='abc.ocr.txt'),'a;')[1]=='brackets:ocr'
    assert brackets(dict(k='par',file='abc.xml'),'(these words)')[0]=='keep'
    assert gazette(dict(k='num',a=18,b=22),'OFFICIAL GAZETTE  2026')[0]=='drop'
    for text in ['List of sources: item','Informative annex: item','It shall remain in force.','Title of the Act: item']:
        assert references(dict(k='eu'),text)[0]=='drop' and references(dict(k='eu',also_operative=True),text)[0]=='keep'
    print('origin and synthetic guards OK')
if __name__=='__main__':check()
