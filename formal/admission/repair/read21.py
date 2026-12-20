"""Independent of prior assignment, not an unseen human reading. Clock words and reference targets."""
from receipts import *
from strong import rule,add,validate
nums={'twenty-four':24,'twenty four':24,'forty-eight':48,'forty eight':48,'seven':7,'sixty':60,'one':1,'two':2,'three':3,'four':4,'five':5,'eight':8,'ten':10,'twelve':12,'fifteen':15,'thirty':30,'ninety':90,'quarenta e oito':48,'keturiasdešimt aštuonias':48,'keturiasdešimt aštuonios':48,'dvidešimt keturias':24,'dvidešimt':20,'neljakümne kaheksa':48,'nelikümmend kaheksa':48}
units={'h':'ore|hours?|godzin\w*|horas?|tundi|tunni|valand(?:os|as|ų)','d':'days?|zile','mo':'months?','y':'years?'}
expr=re.compile(r'(?<![\w-])(?P<n>\d+|'+ '|'.join(sorted(nums,key=len,reverse=True))+r')\s+(?:de\s+)?(?:'+'|'.join('(?P<'+k+'>'+v+')' for k,v in units.items())+r')\b',re.I)
ref=re.compile(r'\b(article|section|art\.|artigo|articolul|artículo)\s+(\d+[a-z]?)(?:\s*(\([0-9a-z]+\)))?',re.I)
head=re.compile(r'\A[ #]*(?:(?:art\.|artigo|artículo|articolul|artikel|article|section|§)\s*)?(\d+[a-z]?)(?:[.\s]|$)',re.I)
def read(x):
 need(set(x)=={'key','text'} and H(x['text'].encode())==x['key'],'source');s=x['text'];v=rule(s,reader='21',scope='clock lexemes, section words and initial label only')
 def obs(m,r,d):
  a,b=m.span();l=len(s[:a].encode());cl=s[a:b].encode();add(v,r,d,a,b,start_byte=l,end_byte=l+len(cl),span=H(cl))
 h=head.search(s)
 if h:obs(h,'list',h[1])
 for m in ref.finditer(s):
  if not h or m.start()>=h.end():obs(m,'reference',list(m.groups()))
 for m in expr.finditer(s):
  z=m['n'].lower();obs(m,'quantity',dict(n=int(z) if z.isdecimal()else nums[z],unit=m.lastgroup))
 validate(v);return v
if __name__=='__main__':
 a=[read(x)for x in map(json.loads,gzip.open('src21.gz'))];write('read21.gz',a);print(collections.Counter(k['role']for v in a for k in v['fields']))
