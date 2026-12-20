"""One final top-100 audit; independent of adaptive ranking and of intervening new labels.
Use only the early frozen priors. Exclude previously known provisions and any fiscal
or other excluded items. Never fit or use ballots, not even for tie-breaking.
"""
import order as ranking
from order import *
from receive import inputs,roll
old=Path('rank/dec16');final=Path('rank/full')
def fix():
 m=json.load(open(old/'freeze.json'));rates=old/'rates.json'
 assert uid([open(x).read() for x in ('order.py','rate.py')])==m['algorithm']
 assert uid(rates.read_bytes())==m['prior']
 priors={tuple(v[:3]):v[3:] for v in json.load(open(rates))}
 ranking.fit=lambda:priors
 return m

def changes():
 d=connect();a,b=[q/'queue.parquet' for q in (old,final)]
 for name,path in zip(['a','b'],[a,b]):d.execute(f"create view {name} as from '{path}' where not seen and not excluded")
 summary=d.execute("""select b.k,count(*),countif(b.position<=100),countif(b.position<=100 and a.position<=100),countif(a.priority!=b.priority),countif(a.tag is not null),countif(b.position<=100 and a.priority!=b.priority) from b left join a using(tag) group by 1 order by 1""").fetchall()
 print('k eligible top retained changes overlap changed-top',summary)
 put(final/'changes.json',summary)

def run():
 expected=sorted(inputs.glob('b*.json'));planned=sorted(Path('plans/retry').glob('b*.json'))
 assert len(expected)==78 and planned and all((roll/f.name).is_file() for f in expected+planned)
 files=sorted(glob.glob('roll/b*.parquet'));assert len(files)==len(expected+planned)
 final.mkdir();base=fix();ranking.order(final,files)
 m=json.load(open(final/'freeze.json'));assert m['prior']==base['prior'] and m['algorithm']==base['algorithm']
 changes()
if __name__=='__main__':run()
