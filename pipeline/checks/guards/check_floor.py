"""Quantify unavoidable vetoes separately on a refreshed draw. No policy updates."""
from test_guards import *

def diagnostic(rs):
    out=C.Counter();bc=C.Counter()
    for x,t,via in rs:
        k=x['kind'];f=G.origin(x);span=G.span(x,t);a,b=span or (0,0)
        if k in ('Repeated word','Numbers and dates') and f in ('pdf','ocr') and re.search(r'[\r\n\u2028\u2029\f]',t[a:b]):
            out['hard_break']+=1;out['break_'+via]+=1
            if 'pdf' in str(x.get('file','')).lower() or 'pdf' in str(x.get('url','')).lower():out['explicit_pdf_break']+=1
            if k=='Repeated word' and re.fullmatch(r'(\S+)\s+\1',t[a:b],re.I):out['exact_pair_break']+=1
        if k!='Punctuation':continue
        if f=='ocr':out['ocr_punctuation']+=1;continue
        if G.brackets(x,t)[1]!='brackets:letter':continue
        ix=[a] if b==a+1 and t[a] in '()[]{}' else G.unmatched(t)
        for i in ix:
            a0=re.search(r'[^\W\d_]*$',t[max(0,i-32):i].lower())[0]
            b0=re.match(r'[^\W\d_]*',t[i+1:i+33].lower())[0]
            if any(G.word(x,a0+c+b0) for c in 'tlf'):
                bc[f+':'+via+':'+str(min(5,len(a0+b0)+1))]+=1
                out['lexical']+=1
                if len(a0+b0)>=2 and i in set(G.unmatched(t)):out['unmatched_lexical_3plus']+=1
                break
    return dict(hits=out,letter_breakdown=bc,optimistic_max_if_all_other_vetoes_removed=len(rs)-sum(out[s] for s in ['hard_break','ocr_punctuation','unmatched_lexical_3plus']))

def run():
    assert len(FRAME)==25
    d=db();mark=L.stat();draw=sample(d);cases,_=hydrate(d,audit()[0],True)
    assert len(cases)==18
    print('negative',diagnostic(cases),flush=True)
    rs=[];i=0;sub=[]
    while len(sub)<1000:
        take=draw[i:i+max(180,round((1000-len(sub))*2.17))];assert take
        vals,_=hydrate(d,take);rs.extend(vals);i+=len(take)
        sub=[e for e in rs if (e[0]['kind'],e[0]['lang']) in PAIRS]
        print(i,len(rs),len(sub),flush=True)
    d.close()
    assert L.stat().st_mtime_ns==mark.st_mtime_ns
    j={'ledger':[mark.st_size,mark.st_mtime_ns],'seed':SEED,'negative':score(cases)}
    for name,rr in [('cross',rs[:1000]),('paired',sub[:1000])]:
        assert len(set(x['key'] for x,t,w in rr))==1000
        r=score(rr);di=diagnostic(rr);print(name,r['kept'],r['reasons'],di,flush=True)
        j[name]=dict(digest=digest('\n'.join(x['key'] for x,t,w in rr)),diagnostics=di,score=r)
    output('floor.json',j)
if __name__=='__main__':run()
