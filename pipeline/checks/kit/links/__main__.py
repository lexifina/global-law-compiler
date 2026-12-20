import argparse,json,itertools
from . import TABLES,pairs,source

def main():
    p=argparse.ArgumentParser();p.add_argument('table',choices=TABLES)
    p.add_argument('--cc');p.add_argument('--limit',type=int);p.add_argument('--check',action='store_true')
    a=p.parse_args();n=0
    for r in itertools.islice(pairs(a.table,a.cc),a.limit):
        if a.check:
            for ref in (r['doc'],r['second'],*r['support']):
                if ref:source(ref)
        else:print(json.dumps(r,ensure_ascii=False))
        n+=1
    if a.check:print(a.table,n,'replayed')
if __name__=='__main__': main()
