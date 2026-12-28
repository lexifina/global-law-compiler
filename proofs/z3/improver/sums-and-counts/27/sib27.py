# proof-id: pf-8c7e9b95d0d6
# not-a-proof: a search of the held Turkish regulations for boards counted the same way; it needs the full collection of texts and claims nothing.
import duckdb,re,collections
c=duckdb.connect(config={'threads':2})
N={w:i for i,w in enumerate('sıfır bir iki üç dört beş altı yedi sekiz dokuz on'.split())};N.update({'onbir':11,'oniki':12,'on bir':11,'on iki':12})
""""""
pat=re.compile(r'([^.;]{0,260}?)kamu ve özel sektör[^.;]{0,60}?temsil ed\w+ (\w+) (?:kişi|üye)[^.;]{0,40}?olmak üzere toplam (\w+(?: \w+)?) (?:kişi|üye)')
tally=collections.Counter();ex={}
for pid,t in rows:
    for m in pat.finditer(t):
        pre,q,tot=m.group(1),m.group(2),m.group(3).split()[0]
        nums=[N[w] for w in re.findall(r'\b(\w+)\b',pre) if w in N and w not in('bir',)]
        key=(q,tot,tuple(nums[-3:]))
        tally[key]+=1; ex.setdefault(key,(pid,m.group(0)[-230:]))
print(len(rows),'provs')
for k,v in tally.most_common(40):
    print(v,k,ex[k][0]); 
for k in tally:
    if k[0].endswith('şer') or k[0].endswith('şar'): print('DIST',k,ex[k])
