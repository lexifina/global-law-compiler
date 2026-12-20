"""Post-inspection masked bilingual spelling check.
No numeric token values, scope positions, ID or quality labels passed to scan.
Recognition only of listed phrases; no unseen vocabulary or legal inference.
"""
from pathlib import Path as P
import re,json,gzip,sys,collections
from cm import H,field,wire
assert __debug__
# Closed vocabulary of written numerals in the inspected phrases; not a general grammar.
words=[('deux','two',2),('trois','three',3),('cinq','five',5),('huit','eight',8),
 ('dix','ten',10),('quinze','fifteen',15),('vingt','twenty',20),('quarante','forty',40),
 ('quarante huit','forty-eight',48),('cinquante','fifty',50),('cent vingt','one hundred and twenty',120)]

def mask(raw):return re.sub(b'[0-9]',b'@',raw)
def scan(hidden,lang):
 assert not re.search(b'[0-9]',hidden)
 lex={row[lang].encode():row[2] for row in words};alts=b'|'.join(sorted(lex,key=len,reverse=True))
 phrase=rb'(?P<w>'+alts+rb')';num=rb'(?P<n>@+)'
 pattern=rb'(?<![a-zA-Z-])'+phrase+rb' \('+num+rb'\)' if lang==0 else rb'(?<!@)'+num+rb' \('+phrase+rb'\)'
 return {m.start('n'):dict(end=m.end('n'),word=field(hidden,*m.span('w')),number=lex[m['w']]) for m in re.finditer(pattern,hidden)}

def verify():
 bands=json.load(open('bands.json'));rows=json.load(gzip.open('addresses.json.gz'))['items'];seen=set();stats=collections.Counter();details=[]
 for item in rows:
  for lang,f in enumerate(item['files']):
   raw=(P('/data/lint')/f['file']).read_bytes();assert H(raw)==f['sha']
   observed=scan(mask(raw),lang);stats['files']+=1;stats['candidate_pairs']+=len(observed)
   marks={f['operand']['start']:f['operand']};found=next(iter(marks)) in observed
   stats[item['category']+(' matched' if found else ' absent')]+=1
   if item['category']=='body':assert found
   if item['id']==bands['id']:
    for table in bands['anchors'][lang]:
     for q in table['digits']:marks[q['start']]=q
   for k,q in marks.items():
    if k not in observed:assert item['id']!=bands['id'];continue
    e=observed[k];w=e['word'];i=w['start'];j=w['end'];n=q['value'];b=q['end']
    assert e['end']==b and e['number']==n==int(raw[k:b]) and H(raw[i:j])==w['sha']
    assert (f['file'],k) not in seen;seen.add((f['file'],k))
    # Change the spelled value only. FR words precede digits, so shift the digit address explicitly.
    repl=words[int(n==words[0][2])][lang].encode();shift=(len(repl)-j+i) if j<=k else 0
    mutant=raw[:i]+repl+raw[j:];alt=scan(mask(mutant),lang)[k+shift]['number']
    assert n==int(mutant[k+shift:b+shift])!=alt
    # Digit only: same hidden input, now different literal. Joint edit escapes consistency alone.
    digit=raw[:b-1]+bytes([48+(raw[b-1]-47)%10])+raw[b:];assert mask(raw)==mask(digit) and int(digit[k:b])!=n
    joint=mutant[:k+shift]+str(alt).encode()+mutant[b+shift:];match=scan(mask(joint),lang)[k+shift]
    assert match['number']==alt==int(joint[k+shift:match['end']]) and H(joint)!=f['sha']
    details.append(dict(id=item['id'],lang=lang,digit=k,slot=e,alternative=alt))
 stats['tested']=len(details);return dict(stats=stats,details=details)
if __name__=='__main__':
 d=verify();print('Spell',dict(d['stats']));b=wire(d)+b'\n';mode,=sys.argv[1:]
 if mode=='stage':
  with open('spell.json','xb') as f:f.write(b)
 else:assert mode=='check' and P('spell.json').read_bytes()==b
