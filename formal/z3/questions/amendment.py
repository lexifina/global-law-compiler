"""Negative evidence only in the supplied historical body. No reconstruction of effect."""
from bind import *
import re

def source():return read('amend/sample.json')
def syntax(s,n,t):
 m=re.fullmatch(r'Section ([0-9]+[A-Z]?) of the (?:principal Act|[a-zA-Z ]+ Act) is amended by deleting the word “([a-zA-Z]+)”',s);require(m and n==m[1]+'.','different heading')
 require(t.startswith('Part: ') and '\n\n' in t,'unrecognised header');i=t.index('\n\n');seen={}
 for token in re.finditer(r'[a-zA-Z]+',t):
  if token.start()>i:seen.setdefault(token[0],A(2,*token.span(),token[0],'first occurrence'))
 return [[A(0,*m.span(2),m[2],'word in deletion command')],list(seen.values())]

def tape(s,n,t):
 x=s.split();require(x[0]=='Section' and x[1]==n.rstrip('.') and x[-7:-1]==['is','amended','by','deleting','the','word'])
 v=x[-1][1:-1];r=[];u=set();i=0;header=True
 for line in t.splitlines(keepends=True):
  if not header:
   j=None
   for b,c in enumerate(line+' '):
    if c.isalpha():
     if j is None:j=b
    elif j is not None:
     w=line[j:b]
     if w not in u:r.append(B(2,t,i+j,i+b,w));u.add(w)
     j=None
  if not line.strip():header=False
  i+=len(line)
 return [[B(0,s,len(s)-1-len(v),len(s)-1,v)],r]

def translate(q):
 x=[p['text'] for p in q['docs']];require(all(p['lang']=='en' for p in q['docs']) and q['type']=='amendment')
 return combine(dict(q,title='narrow'),syntax(*x),tape(*x),'case-sensitive runs of English letters',[
 'Assume this as-passed section is the principal text. Drop the Part line. Ask only whether the quoted word is missing everywhere in this body.',
 'Distinct runs in first-seen order, including standalone paragraph letters. No test of exact paragraph, placement, aliases or actual text at effect.'], 'deletion clause grammar','command tail and letter runs')

def corrupt(c):
 d=c['reader_card'];v=c['rows'][0][0];return dict(d,readback=d['readback'].replace('gives requested '+v,'gives requested taxon'))
def tests():
 s='Section 7 of the principal Act is amended by deleting the word “May”';t='Part: May\n\nMay I? I say yes.'
 def test(v,s=s,n='7.',t=t):trial(dict(type='amendment',docs=[doc(z,'test','en') for z in [s,n,t]],source='control',id='smoke'),translate,v)
 test(False);test(True,t=t.lower().replace('part','Part'));test(True,t=t.replace('May I','Maybe I'));test(None,n='5.');test(None,s=s.replace('May','May I'));test(None,t='May I?');test(None,s=s.replace('deleting','adding'));test(None,t='Part: I\n\n')
if __name__=='__main__':batch('amend',source,translate,tests,'back.json','blind-h18',corrupt)
