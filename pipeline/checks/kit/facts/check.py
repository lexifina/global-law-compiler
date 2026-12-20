"""Run byte- and character-level integrity checks. Never prints source text."""
import hashlib,sys,json,re,unicodedata
from collections import Counter
import pyarrow.parquet as pq
from .source import verify
from .access import highlight
from .audit import sample
from .engine import extract
from .batch import TABLES,CASES,version


def source_check():
    c=Counter()
    for r,_ in sample():
        text=r['text'];doc=r['doc'];assert verify(doc)==(text,'verified')
        c['provisions']+=1;hits=extract(text,doc=doc)
        for row in hits:
            narrow=highlight(row,text)
            assert verify(narrow)==(row['raw'],'verified');c['slices']+=1
            if row['kind']=='number':
                d=row['data'];assert text[d['q_start']:d['q_end']]==d['quantity_raw']
        # Independent restricted exact check: isolated ASCII/presentation digits,
        # no decimals, grouped amounts, suffixes, signs, or obvious dates/ranges.
        for m in re.finditer(r'(?<!\S)\d+(?=\s|$)',text):
            prefix=text[max(0,m.start()-3):m.start()];tail=text[m.end():m.end()+5]
            if re.search(r'[\d.,+-]\s+$',prefix) or re.match(r'\s+[\d.,/+-]',tail):continue
            c['anchors']+=1
            for x in hits:
                if x['kind']!='number' or x['start']!=m.start() or x['end']!=m.end():continue
                # Compare unchanged numeric spelling after digit translation only.
                if x['data']['value']==''.join(str(unicodedata.decimal(i)) for i in m[0]):c['exact']+=1
                else:c['value_not_same']+=1
                break
            else:c['no_same_span']+=1
    print('source',dict(c));return c


def check(subset):
    a=TABLES/(subset+'.json');p=a.with_suffix('.parquet');m=json.loads(a.read_bytes())
    assert version()==m['engine'] and subset==m['subset']
    assert pq.ParquetFile(p).metadata.num_rows==m['counts'].get('facts',0)==sum(m['kinds'].values())
    assert sum(m['languages'].values())==m['counts'].get('read',0)
    if subset.startswith(('practice-','final-')) or subset=='unseen':
        q=CASES/p.name
        with q.open('rb') as h:assert hashlib.file_digest(h,'sha256').hexdigest()==m['input_sha']
        assert pq.ParquetFile(q).metadata.num_rows==m['counts']['inputs']
        assert not m['failures'] and m['counts']['read']==m['counts']['sides']
    return m

if __name__=='__main__':
    if len(sys.argv)==1:source_check()
    for s in sys.argv[1:]:print(s,check(s)['counts'])
