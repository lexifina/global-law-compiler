"""Additive recovery: only previously unread inputs from pinned inventories.
No semantic reconstruction. Never inspect packet/discovery content interactively.
"""
from pathlib import Path
from collections import Counter,defaultdict
import json,re,sys,os,unicodedata as ud,hashlib
import duckdb,pyarrow as pa,pyarrow.parquet as pq
from .batch import records,TABLES,SCHEMA,version,extract,LANG,loadcode
from .source import ROOT,held,meta,indexed,verify
from .inventory import IDX
from .release import sha,check

KEYS='national nat2 sub local extra-cleared'.split()
STAGE=TABLES/'retry-stage/tables'


def norm(t):
    return ud.normalize('NFC',t).replace('\r\n','\n')


def plain(t):
    # Only Markdown typography in source. No changes to the output text.
    return re.sub(r'\\([()\[\].*#_])',r'\1',re.sub(r'(?m)^\*\*([^*\n]+)\*\*[ \t]*$',r'\1',norm(t)))


def match(lines,i,j,target):
    """i:j inclusive 1-based line bounds; return original character bounds."""
    if not i or not j or i<1 or j<i or j>len(lines) or not target.strip():return None
    block='\n'.join(lines[i-1:j]);offset=sum(map(len,lines[:i-1]))+i-1
    a=block.find(target)
    if a>=0:
        if block.find(target,a+1)>=0:return None
        return offset+a,offset+a+len(target),'bounded_exact'
    a=len(block)-len(block.lstrip());b=len(block.rstrip())
    if a>=b:return None
    body=block[a:b];t=target.strip()
    if norm(body)==norm(t):method='canonical'
    elif ' '.join(norm(body).split())==' '.join(norm(t).split()):method='canonical_space'
    elif plain(body)==norm(t):method='markup'
    # At EOF some indexers appended out-of-file notes. Keep only a whole
    # nontrivial, exact source block and report separately as partial.
    elif len(body)>=24 and j>=len(lines)-1 and not any(x.strip() for x in lines[j:]) and t.startswith(body+'\n'):method='partial_eof'
    else:return None
    return offset+a,offset+b,method


def locate(r,j):
    u=r['unit'];p=r['part'];m=meta(p,u);root=ROOT/('' if p=='national' else p)/'corpora'
    roots=[base/unit for base in (root,ROOT/'corpora') for unit in (m['corpus_repo'],u)]
    if x:=m.get('config',{}).get('root'):roots.append(Path(x))
    for base in dict.fromkeys(roots):
        f=(base/r['file']).resolve()
        if not f.is_relative_to(ROOT) or not f.is_file() or f.stat().st_size>64000000:continue
        b,h=held(f);s=b.decode();z=match(s.split('\n'),r['line_start'],j,r['text'])
        if z is None:continue
        a,end,method=z;body=s[a:end];start=len(s[:a].encode())
        doc=dict(part=p,unit=u,act_id=r['act_id'],prov_id=r['prov_id'],file=str(f.relative_to(ROOT)),lang=r['language'],cc=r['cc'],start=start,end=start+len(body.encode()),sha=h)
        assert verify(doc)==(body,'verified')
        return doc,body,method
    return None,None,None


def skipped(key):
    path=(TABLES if key=='extra-cleared' or not STAGE.is_dir() else STAGE)/('inventory-'+key+'.parquet')
    parent=key if key.startswith('extra') else 'constitution-'+key;m=check(parent)
    assert sha(path)==m['input_sha'];bad=Counter();unread=defaultdict(list);successful=set()
    for r in records(path):
        doc,_,why=indexed(r);u=(r['part'],r['unit'])
        if doc:successful.add((*u,r['act_id']));continue
        bad[why]+=1;unread[u].append((r,why))
    assert bad==m['failures'] and len(successful)==m['acts_read']
    return unread,successful,m['input_sha']


def bounded(p,u,rows,db):
    # Obtain line_end from the exact same index row, not from its neighbours.
    ids=sorted({r['prov_id'] for r,why in rows if why not in ('empty','missing_source')})
    ends=defaultdict(set)
    if ids:
        q=f"select act_id,prov_id,file,line_start,line_end,text from '{IDX(p)/u}/provisions.parquet' where prov_id in (select unnest(?))"
        for a,k,f,i,j,t in db.execute(q,[ids]).fetchall():ends[a,k,f,i,t].add(j)
    for r,why in rows:
        js=ends[r['act_id'],r['prov_id'],r['file'],r['line_start'],r['text']]
        if len(js)==1:d,t,method=locate(r,next(iter(js)))
        else:d=t=method=None
        yield r,why,d,t,method


def run(name):
    keys={'constitutions':KEYS,'discovery':['extra-unseen']}[name]
    db=duckdb.connect(config={'threads':1,'memory_limit':'1GB'})
    subset='recovered-'+name;path=TABLES/(subset+'.parquet');tmp=path.with_suffix('.partial');ver=version()
    c=Counter();failed=Counter();methods=Counter();langs=Counter();kinds=Counter();loaded=Counter();parents={};acts=set();new=set();buf=[]
    def flush():
        if buf:w.write_table(pa.Table.from_pylist(buf,schema=SCHEMA));buf.clear()
    with pq.ParquetWriter(tmp,SCHEMA,compression='zstd') as w:
        for key in keys:
            unread,success,parents[key]=skipped(key)
            for (p,u),rows in unread.items():
                for r,why,d,t,method in bounded(p,u,rows,db):
                    c['inputs']+=1;c['sides']+=1
                    if d is None:failed[why]+=1;continue
                    assert all(x is not None for x in d.values());a=p,u,d['act_id'];acts.add(a)
                    if a not in success:new.add(a)
                    methods[method]+=1;c['read']+=1;c['verified']+=1;c['characters']+=len(t);langs[d['lang']]+=1
                    if not (LANG/(loadcode(d['lang'])+'.json')).exists():loaded[d['lang']]+=1
                    hits=extract(t,doc=d)
                    if not hits:c['zero_hits']+=1
                    for h in hits:
                        assert 0<=h['start']<h['end']<=len(t) and t[h['start']:h['end']]==h['raw']
                        if method=='partial_eof':h['reasons']=[*h['reasons'],'partial_source_index_suffix_absent']
                        if method=='markup':h['reasons']=[*h['reasons'],'source_markup']
                        h.update(subset=subset,side='doc',case_id=None,data=json.dumps(h['data'],ensure_ascii=False,separators=(',',':')))
                        kinds[h['kind']]+=1;c['facts']+=1;buf.append(h)
                        if len(buf)>=4096:flush()
            print(key,c,failed,methods,flush=True)
        flush()
    assert ver==version() and pq.ParquetFile(tmp).metadata.num_rows==c['facts']
    m=dict(subset=subset,engine=ver,parent_sha=parents,counts=c,methods=methods,failures=failed,acts_read=len(acts),additional_acts=len(new),kinds=kinds,languages=langs,no_pack=loaded)
    dst=path.with_suffix('.json');temp=dst.with_suffix('.meta.partial');temp.write_text(json.dumps(m,indent=1,sort_keys=True)+'\n');os.replace(tmp,path);os.replace(temp,dst)
    return m

if __name__=='__main__':
    for k in sys.argv[1:]:run(k)
