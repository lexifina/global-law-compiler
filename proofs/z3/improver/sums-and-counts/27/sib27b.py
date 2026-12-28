# proof-id: pf-fc7a155e924b
# not-a-proof: a search of the held regulations of one university for stated board sizes; it needs the full collection of texts and claims nothing.
import duckdb,re
c=duckdb.connect(config={'threads':2})
""""""
print(len(rows))
for pid,t in rows:
    for s in re.split(r'(?<=\.) ',t):
        if 'toplam' in s and ('oluşur' in s):
            print(pid.split('/')[-1][:30], '|', re.sub(r'\s+',' ',s)[:330]); break
