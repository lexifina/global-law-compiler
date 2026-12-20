"""Commit + source-digest-gated AST segment index (byte offsets)."""
from eu import *
import gzip,collections
TREES={'ee':'p2-ee/gen3','pl':'p4-pl/gen2','be':'p9-lang/gen9/be','ch':'p9-lang/gen9/ch'}
def prep(u,s):
    d=T.db();a=T.folder('national',u);m=T.read(a/'META.json');
    ids={i for i,title in d.sql(f"select act_id,title from '{a}/acts.parquet' where act_id in(select act from 'pin.parquet' where part='national' and unit='{u}' and not ambiguous)").fetchall() if title and not T.restricted(title)}
    hits={};n=0
    for f in sorted(P('/data/lint/ast-store/glc-'+s).glob('**/tables/node.jsonl')):
        hashes={x['source_sha256'] for x in map(json.loads,f.with_name('acquisition.jsonl').open()) if x.get('commit')==m['corpus_commit']}
        wanted={}
        with f.open() as stream:
            for r in map(json.loads,stream):
                k=r['kind'];tid=r['tree_id']
                if k=='instrument':
                    e=r.get('ext',{});name=e.get('file');h=r['segments'][0][0]
                    if h in hashes and name and (e.get('act') in ids or (u=='ee' and name.rsplit('/',1)[0] in ids)) and not T.metadata(name) and T.uid(name)!=T.FILE:
                        token=T.uid(name);n+=1
                        if token in hits:hits[token]=None;continue
                        hits[token]=[h,[]];wanted[tid]=hits[token]
                elif tid in wanted:
                    h,spans=wanted[tid]
                    for sig,l,b,_ in r['segments']:
                        if sig==h:spans.append((l,b,k if r['state_printed']=='text' and r['quality']=='ok' else 'uncertain'))
    print(u,len(ids),n,len(hits),collections.Counter(k for x in hits.values() if x for _,_,k in x[1]).most_common(9));
    with gzip.open(u+'.gz.new','wt',compresslevel=3) as fp:json.dump(hits,fp)
    os.replace(u+'.gz.new',u+'.gz')
if __name__=='__main__':
    for u,s in TREES.items():prep(u,s)
