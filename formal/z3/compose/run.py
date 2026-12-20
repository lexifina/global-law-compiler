"""One JSON act (UTF-8) to IR+certificate trace, or one line per act in --stream."""
import argparse,sys,gzip,time
from extract import extract
from solve import *

def solve(a):
 p=extract(a);qs=list(limited(p));s=Engine(p);rows=[s.answer(q) for q in qs]
 return p,rows,s.background,s.proofs

def totals(rows):
 stats=Counter()
 for z in rows:
  stats['asked']+=1;stats[z.get('positive',{}).get('result','unknown')]+=1;stats['neg_'+z.get('negative',{}).get('result','unknown')]+=1
  stats['signals']+=z['signal'];stats['certified']+=z['hit'];stats['abstain']+=z['verdict']=='UNKNOWN';stats['multi']+=z['variables']>=2
 return stats

def run(a):
 p,rows,b,counts=solve(a)
 return dict(excellent=[],diagnostic_only=True,program=p.export(),background=b,questions=rows,metrics=p.metrics(),solver_calls=counts,positive_questions=totals(rows),status='UNKNOWN' if p.unknowns or p.drop or not rows or any(r['verdict']=='UNKNOWN' for r in rows) else 'scoped answers only')

def main():
 z=argparse.ArgumentParser(description=__doc__);z.add_argument('act',nargs='?',default='-');z.add_argument('--stream',action='store_true');z.add_argument('--summary',action='store_true');a=z.parse_args()
 f=sys.stdin if a.act=='-' else gzip.open(a.act,'rt') if a.act.endswith('.gz') else open(a.act)
 for o in map(json.loads,f) if a.stream else [json.load(f)]:
  ans=run(o)
  if a.summary:
   del ans['program'];del ans['background'];del ans['questions']
  print(dump(ans))
if __name__=='__main__':main()
