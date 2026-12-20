"""Read-only bridge from lawlint provisioning index to exact held bytes."""
from pathlib import Path
import hashlib, json
from functools import lru_cache

ROOT=Path('/data/lint')

def sha(b):
    return hashlib.sha256(b).hexdigest()

@lru_cache(maxsize=256)
def meta(part,unit):
    p=ROOT/('' if part in ('nat','national') else part)/'index'/unit/'META.json'
    return json.loads(p.read_bytes())

@lru_cache(maxsize=8)
def held(f):
    b=f.read_bytes()
    return b,sha(b)

def locate(part,unit,r):
    base=ROOT/('' if part in ('nat','national') else part)/'corpora'
    f=(base/meta(part,unit)['corpus_repo']/r['file']).resolve()
    if not f.is_relative_to(ROOT) or not f.is_file() or f.stat().st_size>64000000:
        return None
    b,h=held(f); t=r['text'].encode()
    if not t: return None
    a=b.find(t)
    if a<0: return None
    if b.find(t,a+1)>=0:
        line=r.get('line_start')
        if not line: return None
        p=0
        for i in range(line-1):
            p=b.find(b'\n',p)+1
            if not p: return None
        a=b.find(t,p)
        if a<0 or b.find(b'\n',p,a)!=-1 or b.find(t,a+1,b.find(b'\n',a) if b.find(b'\n',a)>=0 else len(b))>=0: return None
    return dict(part=part,unit=unit,act_id=r['act_id'],prov_id=r['prov_id'],file=str(f),lang=r['language'],cc=r['cc'],start=a,end=a+len(t),sha=h)


def indexed(r):
    """Strict location; fall back to whitespace alignment only with a unique match."""
    text=r['text'];unit=r['unit'];part=r['part'];name=r['file']
    if not text or not text.strip():return None,None,'empty'
    t=text.encode();m=meta(part,unit);repo=m['corpus_repo']
    bases=[ROOT/('' if part=='national' else part)/'corpora',ROOT/'corpora']
    candidates=[base/x for base in bases for x in (repo,unit)]
    if (p:=m.get('config',{}).get('root')):candidates.append(Path(p))
    status='missing_source'
    for root in dict.fromkeys(candidates):
        f=(root/name).resolve()
        if not f.is_relative_to(ROOT) or not f.is_file():continue
        if f.stat().st_size>64000000:status='oversize_source';continue
        b,h=held(f);a=b.find(t);k='exact';length=len(t)
        if a>=0 and b.find(t,a+1)>=0:
            line=r.get('line_start');a=-1;k='line'
            if line and line>0:
                start=0
                for _ in range(line-1):
                    start=b.find(b'\n',start)+1
                    if not start:break
                if start or line==1:
                    j=b.find(t,start);nl=b.find(b'\n',start);nl=nl if nl>=0 else len(b)
                    if start<=j<nl and b.find(t,j+1,nl+len(t)-1)<0:a=j
            if a<0:status='ambiguous_source';continue
        if a<0:
            status='source_mismatch';compact=b' '.join(t.split())
            if not compact or len(b)>16000000 or compact not in b' '.join(b.split()):continue
            # Anchor by the first token; no wildcard substitution or normalization of extracted text.
            import re
            tokens=t.split();positions=[]
            for match in re.finditer(re.escape(tokens[0]),b):
                z=match.end()
                for token in tokens[1:]:
                    space=re.compile(rb'\s+').match(b,z)
                    if not space or not b.startswith(token,space.end()):break
                    z=space.end()+len(token)
                else:
                    positions.append((match.start(),z))
                    if len(positions)>1:break
            if len(positions)!=1:continue
            a,end=positions[0];length=end-a;k='whitespace'
        doc=dict(part=part,unit=unit,act_id=r['act_id'],prov_id=r['prov_id'],file=str(f.relative_to(ROOT)),lang=r['language'],cc=r['cc'],start=a,end=a+length,sha=h)
        return doc,b[a:a+length].decode(),k
    return None,None,status


def verify(doc,text=None):
    """Cases: validate a whole packet. Unseen: validate an indexed source slice."""
    a=doc['start'];z=doc['end']
    if text is None:
        f=(ROOT/doc['file']).resolve()
        if not f.is_relative_to(ROOT) or not f.is_file():return None,'missing_source'
        if f.stat().st_size>64000000:return None,'oversize_source'
        b,h=held(f)
    else:
        b=text.encode();h=sha(b)
    if h!=doc['sha']:return None,'hash_mismatch'
    if not 0<=a<=z<=len(b):return None,'bad_span'
    data=b[a:z].decode()
    if text is not None and data!=text:return None,'packet_span'
    return data,'verified'
