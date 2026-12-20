"""Constitution act index vs hit-bearing acts, not an act completeness test."""
from .inventory import PARTS,units,BLOCK,BASE
from .cleared import ALLOW
import duckdb,csv,sys

def coverage():
    db=duckdb.connect(config={'threads':1,'memory_limit':'512MB'})
    for p in PARTS:
        f=BASE/'tables'/f'constitution-{p}.parquet'
        paths=[str(f),str(f.with_name('extra-cleared.parquet')),str(f.with_name('recovered-constitutions.parquet'))]
        hit=dict(db.execute("select doc.unit,count(distinct doc.act_id) from read_parquet(?) where doc.part=? group by 1",[paths,p]).fetchall())
        for u,n,_ in units(p):
            status='cleared' if u in ALLOW else 'excluded' if u.split('-')[0] in BLOCK else 'run'
            k=hit.pop(u,0);assert k<=n and (status!='excluded' or not k)
            yield p,u,n,status,k
        assert not hit

if __name__=='__main__':
    w=csv.writer(sys.stdout);w.writerow(['part','unit','indexed_acts','batch','acts_with_hits']);w.writerows(coverage())
