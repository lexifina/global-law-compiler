"""Only anonymized source-verified screened acts. Emit only into restricted blind packets."""
from counted import sample
from hashlib import sha256
import re,sys,unicodedata

def acts():
    a=[x for x in sample() if x['level']=='acts']
    assert len(a)==len({x['group'] for x in a})==320 and len({x['lang'] for x in a})==22
    return a

def order(a,session):
    assert session in ('A','B')
    return sorted(a,key=lambda x:sha256(('blind17|'+session+'|'+x['group']).encode()).digest())

def scrub(x):
    text=x['clip']; assert ' | ' in text and len(text)<600 and not re.search(r'https?:|www\.|@|\n',text,re.I)
    # Keep only lower-case runs and short numbers beyond existing masks.
    text=re.sub(r'[^\W\d_]+',lambda m:m[0] if m[0].islower() else '□',text)
    text=re.sub(r'\d{3,}','□',text)
    text=''.join(c for c in text if not unicodedata.category(c).startswith(('C','M')))
    text=''.join('□' if (c.isalpha() and not c.islower()) or c in '@<>`' else c for c in text)
    text=re.sub(r'\d{3,}','□',text)
    assert all(c.islower() for c in text if c.isalpha()) and not re.search(r'\d{3,}|[@<>`]',text)
    assert re.fullmatch('[a-z]{2}',x['lang']) and x['k'] in ('dup','par','seq')
    return ' '.join([x['k'],x['lang'],text])

def packet(a,session):
    out=[]
    for j,x in enumerate(order(a,session)):
        if j%10==0:out.append(f'Block {j//10+1:02d}')
        out.append('%02d.%d %s'%(j//10+1,j%10,scrub(x)))
    return '\n'.join(out)+'\n'

def sha(s):return sha256(s.encode()).hexdigest()
if __name__=='__main__':
    a=acts(); s=sys.argv[1]
    if s=='check':
        for k in ('A','B'):
            p=packet(a,k);print(k,len(p.splitlines()),len(p.encode()),sha(p))
    elif s in ('A','B') and not sys.stdout.isatty():sys.stdout.write(packet(a,s))
    else:raise ValueError('must specify session or check')
