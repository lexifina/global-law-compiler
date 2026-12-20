"""Read exactly one completed fact partition. Never combine holdout panels."""
from .batch import records,version,TABLES
import json,sys,argparse


def highlight(row,text):
    """Return a new reference, restricted to the finding's raw UTF-8 span.
    Supply the *whole provision* text, previously verified against doc.sha.
    """
    d=row['doc'];a=row['start'];b=row['end']
    if not 0<=a<b<=len(text) or row['raw']!=text[a:b] or len(text.encode())!=d['end']-d['start']:
        raise ValueError('not this provision or span')
    start=d['start']+len(text[:a].encode())
    return dict(d,start=start,end=start+len(row['raw'].encode()))


def table(subset,kind=None,case_id=None):
    """Yield dicts like extract() plus case_id, subset and side."""
    if not subset or not subset.replace('-','').isalnum() or subset.startswith('inventory-'):
        raise ValueError('one literal partition name required')
    path=TABLES/(subset+'.parquet');info=json.loads(path.with_suffix('.json').read_bytes())
    if info['engine']!=version() or info['subset']!=subset:raise ValueError('stale table')
    for row in records(path):
        if kind and row['kind']!=kind or case_id and row['case_id']!=case_id:continue
        row['data']=json.loads(row['data']);yield row


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('subset');p.add_argument('--kind');p.add_argument('--case-id');p.add_argument('--count',action='store_true')
    args=p.parse_args();rows=table(args.subset,args.kind,args.case_id)
    if args.count:print(sum(1 for _ in rows))
    else:
        for row in rows:print(json.dumps(row,ensure_ascii=False))

if __name__=='__main__':main()
