from span16 import *
from groups16 import check,groups
reg=REG/'records.gz';need(H(reg.read_bytes())==Path('inputs.sha').read_text().splitlines()[2].split()[0],'pin')
rows={x['id']:x for x in load('map17.gz')};v={x['key']:x['ref']for x in load('refs17.gz')};S={r['source']['sha256']for r in load('read17.gz')};gg=groups();mine=check('held17.locks');c=collections.Counter();out=[];seen=set()
for ps,x in load(reg):
 i='kit:'+x['receipt']
 if i not in rows:continue
 need(i not in seen and i==receipt(x)and gg[i]in mine,'receipt');seen.add(i);q=x['question'];w=rows[i]['channel'];need(ps[0].startswith('waves/'+w+'/'),'wave')
 if 'reason'in rows[i]:continue
 refs=[v[k]for k in rows[i]['keys']];need([loc(a)for a in refs]==[loc(d)for d in (q['doc'],q['second'])if d],'pointer')
 if not all(r['sha']in S for r in refs):continue
 out.append(x);c[w,q['template']]+=1
print(c);need(set(rows)==seen,'coverage');p='records17.gz'
if Path(p).exists():need(list(load(p))==out,'drift')
else:write(p,out)
