"""Narrow crosswalk from short review references to bulk coordinates.
Only join an unambiguous place. Retain all original IDs and the reviewer locator.
A human shortlist label 'dup' or 'world' is weaker than a matching machine receipt.
"""
from common import *
# Verified act fragments on the same unit, matched against the literal quotation.
# Do not join r19: the two tokens in the review differ from the held hit.
places={
 's8a-013':'decret-2024-874#art:69','s8a-014':'arrete-2025-09-06-203902#art:7',
 's8a-016':'habitation#art:r445-24','s8a-017':'travail#art:r6241-19',
 's8a-019':'code/bpc/7189#text','s8a-020':'code/puc/50261#text','s8a-021':'code/hsc/1267.61#text',
 's8a-023':'mercantile-law-act-1880#sec:40','s8a-024':'navy-act-1954#sec:41','s8a-025':'counties-act-1956#sec:360',
 's8a-056':'arrete-2025-09-06-203902#art:7','s8a-057':'arrete-2024-04-15-441379#legiarti:49441387',
 's8a-059':'03-2020-evi-viii-torveny#art:i','s8a-060':'02-247-2008-korm-rendelet#art:13~2',
 's8a-062':'code/bpc/7189#text','s8a-063':'003-child-care-and-protection#sec:245',
 's8a-065':'007-providing-for-th#art:23~4',
 's8b-r00':'sl/2022/0112#sch:3','s8b-r01':'sl/2016/0154#sec:225','s8b-r02':'code/bpc/7189#text',
 's8b-r03':'acts/decreto/2015/56423#text','s8b-r07':'acts/perbup/2020/134#art:53~2',
 's8b-r08':'acts/perbup/2021/6#art:4','s8b-r09':'acts/perbup/2024/14#art:22',
 's8b-r10':'acts/peraturan-daerah/2018/1#art:6','s8b-r11':'acts/perda/2018/31#art:473',
 's8b-r12':'acts/perbup/2019/28#pre','s8b-m00':'2026-942-relatif-a-la-refonte-totale-des-listes#art:26',
}
def coord(revs):
 import duckdb
 f=W/'w08/bulk/hits.parquet'
 if not f.exists():return {}
 d=duckdb.connect(config={'threads':2,'memory_limit':'800MB'})
 data=C.defaultdict(list)
 for c,unit,part,act,prov,m,w,r,t,url in d.execute(f"select cc,unit,part,act_id,prov_id,method,word,repair,ctx,url from '{f}' where method in ('tree','world') and (kind='extra' or (kind='missing' and cc='ms' and repair='in' and word='Criminal'))").fetchall():
  data[c].append((unit,part,act,prov,m,w,r,t,url))
  if unit!=c:data[unit].append(data[c][-1])
 d.close()
 out={}
 for i,x in revs.items():
  if i not in places and i!='s8a-066':continue
  q=' '.join(x['quote'].split()); matches=C.defaultdict(set)
  for u,part,a,p,m,w,r,ctx,url in data[x['cc']]:
   if not q or q not in ' '.join((ctx or '').split()):continue
   if i=='s8a-066':
    if not (x.get('url') and url==x['url'] and m=='tree' and w=='Criminal' and r=='in' and 'Assistance Criminal' in q):continue
    mark='w:in'
   else:
    if not p.endswith(places[i]) or not w or not re.search(r'(?<!\w)'+re.escape(w+' '+w)+r'(?!\w)',q,re.I):continue
    mark='d:'+uid(w.lower())
   matches[u,'national' if part=='index' else part,a,p,mark].add({'tree':'tree','world':'comparison'}[m])
  if len(matches)==1:
   loc,ms=next(iter(matches.items()));out[i]=(loc,sorted(ms))
 return out
