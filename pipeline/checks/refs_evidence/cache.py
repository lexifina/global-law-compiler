from eu import *
from collections import Counter,defaultdict

def ends(rows):return {r[2] for r in rows if r[2]}
def fset(rows):return {r[0] for r in rows}
def status(rows):
    end=max(ends(rows),default=None)
    if end and end<'9999-12-31' and all(r[0]=='0' and r[2] and (not r[1] or r[1]<=end) for r in rows):
        return 'ended',end
    return 'unknown',end

def load():
    archive=T.read('archive.json');cache={};asked=set();errs=Counter();n=0
    for p in LIVE.glob('*.json'):
        j=T.read(p);f=p.with_suffix('.csv');n+=1
        assert p.stem==j['sha256']==hashlib.sha256(f.read_bytes()).hexdigest() and not asked.intersection(j['asked'])
        asked.update(j['asked']);seen=defaultdict(set)
        for r in csv.DictReader(f.open()):
            for k in ('eiv','eov'):
                if r[k]:assert date.fromisoformat(r[k]).isoformat()==r[k]
            seen[r['c']].add((r['f'],r['eiv'],r['eov']))
        for c in j['asked']:
            fresh=seen[c];old=archive[c];s,e=status(fresh)
            if ends(fresh)!=ends(old) or fset(fresh)!=fset(old):s='conflict'
            elif s=='ended' and status(old)[0]!='ended':s='conflict'
            errs[s]+=1
            cache[c]=dict(register_status=s,end_date=e,retrieved=j['at'],proof=p.stem,values=sorted(fresh))
    print('batches',n,'asked',len(asked),'missing',len(set(archive)-asked),errs)
    for file in ('../../qa/audit83/reg83.tsv','../../qa/eu63/register.csv'):
        compare=defaultdict(set)
        for r in csv.DictReader(open(file)):
            if 'p' in r:
                if r['p'].endswith('end-of-validity'):compare[r['c']].add(r['d'])
            else:compare[r['c']].add((r['f'],r['eov']))
        result=Counter()
        for c,other in compare.items():
            if c not in cache:result['no-overlap']+=1;continue
            vals=cache[c]['values'];here=ends(vals) if '83' in file else {(x,z) for x,y,z in vals}
            result['same' if other==here else 'different']+=1
        print(file,result)
    T.output('cellar.json',dict(sorted(cache.items())))
if __name__=='__main__':load()
