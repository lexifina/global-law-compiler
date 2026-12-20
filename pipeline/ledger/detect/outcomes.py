from common import *
from receive import label
from align import connect
# Publish against accepted keys. Never project sample rates or add new unreviewed observations to the error count.
def derive():
 d=connect();a=json.load(open('roll/summary.json'));s=a['scan'];f=json.load(open('ledger/raw.json'))
 d.execute("create view existing as select * from 'ledger/all.parquet'");d.execute("create view links as select l.* exclude(key),i.key from 'ledger/links.parquet' l join 'ledger/identity.parquet' i on l.key=i.source where not excluded");d.execute("create view grp as select key,ambiguous,found_by as found,status from existing where scope='law' and (starts_with(key,'r:') or key in (select key from 'ledger/sets.parquet'))")
 cnt={};last={}
 for k,n,t,c,o,r,m in d.execute("""select k,count(*),count(distinct key),count(distinct key) filter(status='copy' and scope='law'),count(distinct key) filter(status='official' and scope='law'),count(distinct key) filter(status='rejected' and scope='law'),count(distinct key) filter(links.ambiguous) from links left join existing using(key) group by 1""").fetchall():
  nm=label.get(k,{'b7':'Earlier list search','b8':'Earlier wording search','d8':'Earlier search across writing systems'}.get(k,k));cnt[nm]=dict(matches=n,distinct=t,copy=c,official=o,rejected=r,ambiguous=m)
  if k in label:last[nm]=c
 sizes=dict(d.execute('select channel,count(*) from \'ledger/links.parquet\' group by 1').fetchall());excluded=dict(d.execute('select channel,count(*) from \'ledger/links.parquet\' where excluded group by 1').fetchall())
 consistent=sizes.get('pass')==a['rollout']['flags']+(d.execute("select count(*) from 'roll/c*.parquet'").fetchone()[0] if glob.glob('roll/c*.parquet') else 0)  # DET1 18 Dec 2026: + rebuilt-text pass rows
 if consistent:
  for nm,q in s.items():q['real']=last.get(nm,0);q['official']=cnt.get(nm,{}).get('official',0)
 nums=d.execute("""select count(*) filter(starts_with(key,'r:') and status='flag'),count(*) filter(not starts_with(key,'r:')),count(*) filter(ambiguous),count(*) filter(len(found)>1) from grp""").fetchone()
 note='Real counts distinct matches to confirmations on our copy, including the blind readings. Official matches are separate. Matching older findings requires an unambiguous diagnostic in the same indexed provision. A match is not a new confirmation. Results for earlier searches are separate from the current pass.'
 return dict(**({'scan':s} if consistent else {}),matched=dict(results=cnt,raw=sum(sizes.values()),further_exclusions=sum(excluded.values()),unread_candidates=nums[0],linked=nums[1],ambiguous=nums[2],multiple=nums[3],current=consistent,note=note))
if __name__=='__main__':
 result=derive();put('roll/outcomes.json',result);print(result['matched']['current'])
