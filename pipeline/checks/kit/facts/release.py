"""Verify release partitions, without reading packet or hit content. CLI prints JSON."""
from collections import Counter
import hashlib,json
import pyarrow.parquet as pq
from .batch import version,TABLES,SCHEMA
from .check import check

OPT_IN=(3,6)
GROUPS={
 'packets':'practice-A practice-B final-A final-B',
 'v11_packets':' '.join(f'v11-w{n:02}-'+s for n in OPT_IN for s in ('practice-A','practice-B','final-A','final-B')),
 'anchors':'unseen',
 'whole_act_index':'extra-unseen',
 'constitutions':'constitution-national constitution-nat2 constitution-sub constitution-local constitution-intl',
 'cleared':'extra-cleared',
 'constitution_retry':'recovered-constitutions',
 'expansion_retry':'recovered-discovery',
 'supplement':'extra-west extra-north extra-central extra-east extra-more extra-large',
}

def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def coverage(group):
    counts=Counter();failures=Counter();info={'subsets':GROUPS[group].split()};outputs={}
    for key in info['subsets']:
        m=check(key);c=Counter(m['counts']);path=TABLES/(key+'.parquet')
        assert pq.ParquetFile(path).schema_arrow.equals(SCHEMA),key
        assert c['read']+sum(m['failures'].values())==c['sides'],key
        assert c['verified']+c['exact']+c['line']+c['whitespace']==c['read'],key
        if group=='v11_packets':
            from .rolling import verify
            verify(key)
        elif key.startswith('recovered-'):
            expected='national nat2 sub local extra-cleared' if group=='constitution_retry' else 'extra-unseen'
            assert set(m['parent_sha'])==set(expected.split())
            total=0
            for name,digest in m['parent_sha'].items():
                parent=check(name if name.startswith('extra') else 'constitution-'+name)
                assert parent['input_sha']==digest
                total+=sum(parent['failures'].values())
            assert c['inputs']==total==c['sides'] and sum(m['methods'].values())==c['read']
            assert 0<=m['additional_acts']<=m['acts_read']<=c['read']
            info.update(methods=m['methods'],additional_acts=m['additional_acts'],acts_read=m['acts_read'],parent_sha=m['parent_sha'])
        elif group not in ('packets','anchors'):
            k=key.removeprefix('constitution-');p=TABLES/('inventory-'+k+'.parquet')
            inv=Counter(json.loads(p.with_suffix('.json').read_bytes()))
            assert c['inputs']==inv['provisions']==c['sides'],key
            assert inv['mapped_acts']>=m['acts_read'],key
            if group=='constitutions':assert inv['acts']==inv['mapped_acts']+inv['excluded_acts'] and not inv['unbalanced']
            if group=='whole_act_index':assert inv['acts']==inv['mapped_acts'] and not inv['not_mapped']
            if p.exists():assert sha(p)==m['input_sha'],key
            counts.update(acts_read=m['acts_read'],mapped_acts=inv['mapped_acts'],excluded_acts=inv['excluded_acts'])
        if group=='anchors':assert c['inputs']==c['sides']
        failures.update(m['failures']);counts.update(c);counts.update(no_pack=sum(m['no_pack'].values()))
        outputs[key]=sha(path)
    return dict(info,**counts,failures=dict(failures),sha256=outputs)


def release():
    return dict(engine_sha256=version(),coverage={k:coverage(k) for k in GROUPS})

if __name__=='__main__':print(json.dumps(release(),indent=2))
