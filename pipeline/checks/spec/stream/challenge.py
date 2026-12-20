"""Disposable invented cases; not used as evidence of correctness against documents."""
from measure import *
ED='0'*64;HEAD='@ '+ED+'\n';FP='b'*32
D=['D',2,12,2000,2,29,'-'];E=['D',7,17,1900,2,29,'-'];W=['W',0,2,1];F=['F',0,1,2,3]
L=lambda xs:['L',list(range(len(xs))),xs,'-']
I=lambda xs:['I',[[2*i,2*i+1,a,b] for i,(a,b) in enumerate(xs)]]
def make(events,head=HEAD,fp=FP):return head+json.dumps([fp,'local','pl',0,0,0,0,0,0,[],events])+'\n'

def run(exe,data,why=None,check=None):
 with tempfile.TemporaryDirectory(dir=Path.cwd()) as t:
  p=subprocess.run([exe],input=data,capture_output=True,text=True,cwd=t,timeout=4)
  if why:
   need(p.returncode and why in p.stderr+p.stdout,'unexpected error '+why+': '+p.stderr[:50]);return
  need(p.returncode==0 and p.stdout=='parts 1 rows 2\n','control')
  for m in MOD:
   seq,bits=check[m]
   ctx=f'{m} edition=formal-bulk-v2/snapshot/{ED} day=unknown subject=extracted-facts completeness=copy-unverified reading=printed savings=all-unchecked'
   wire=HEAD+FP+' '+seq+'\n'+FP+'\n';result=f'{FP} {bits} {ctx}\n{FP} ?no-question {ctx}\nend {m} 2\n'
   for ext,want in [('wire',wire),('result',result)]:
    got=(Path(t)/(m+'.'+ext)).read_text();need(want==got,'control '+m+' '+ext)

def exercise():
 exe=reader()
 events=[D,W,F,E,D,['W',1,2,2],L([1,2,3,4]),L([1,2,4,5]),L([1,2,2,3]),I([(-2,0),(1,2),(2,4),(6,7),(8,9)])]
 expect={'seq':('1,2,3,4 1,2,4,5 1,2,2,3','011'),'band':('-2,0,1,2 1,2,2,4 2,4,6,7 6,7,8,9','0110'),'cal':('2000,2,29 1900,2,29 2000,2,29','010'),'week':('2000,2,29,1 2000,2,29,2','01')}
 run(exe,make(events)+make([F],''),check=expect);print('4 exact input and 4 output controls: 12 votes incl both signs; 4 empty answers')
 negative=[('','empty stream'),(HEAD,'empty stream'),('bad\n','unbound'),(HEAD+'bad\n','record'),(make([],'@ bad\n'),'edition'),(make([],fp='z'*32),'record'),(make([]).replace('"local"','"national"'),'record')]
 for reason,groups in [('bad event',[[D,F,W],[D,['W',0,4,1]],[W],[L([1,2,3])],[L([1]*81)],[['L',[0,0,2,3],[1,2,3,4],'-']],[['L',[0],[1,2,3,4],'-']],[I([(0,1)]*3)],[I([(0,1)]*121)]]),
   ('record',[[['L']],[['D',1]],[['I']],[['W']],[['D',2,3,1.25,4,4,'-']],[['I',[[3,4,5]]]]]),
   ('packet unfinished',[[E,['W',0,7,0]],[D,['W',0,2,7]],[I([(1,2)]*4)],[I([(1,2),(3,4),(5,5),(7,8)])]])]:
  for ev in groups:negative.append((make(ev),reason))
 for j,(x,w) in enumerate(negative):run(exe,x,w)
 print('reader refused',len(negative),'bad streams')
if __name__=='__main__':exercise()
