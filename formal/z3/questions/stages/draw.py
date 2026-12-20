import sys,hashlib,json,re
sys.path.insert(0,'.')
from probe_english import c
# Concordance in one held provision. Use only listed constitutions, one row per jurisdiction if possible.
DEV='ke za ie mt'.split()
TEST='my ug bd pk lk gh zw bw tz zm ng sg jm ag bb bs na sz ws sl gm mu sc gy ki fj ca'.split()
actSpecial={'ke':'as-made/2010/constitution-of-kenya','ie':'bunreacht','za':'constitution/constitution','pk':'constitution/1973/constitution-of-the-islamic-republic-of-pakistan','lk':'constitution/constitution','sg':'acts/constitution-of-the-republic-of-singapore','ws':'constitution/constitution','fj':'act/2013/constitution-of-the-republic-of-fiji-promulgation','ca':'constitution/1867'}
def entries(cc):
 a=actSpecial.get(cc,'constitution');sha=lambda t:hashlib.sha256(t.encode()).hexdigest()
 for p,f,s,t,h in c.execute(f"""select prov_id,file,seq,text,text_sha256 from '../../index/{cc}/provisions.parquet' where act_id=? and regexp_matches(text,?) and regexp_matches(text,?) and regexp_matches(text,?) and not regexp_matches(text,?) order by seq""",[a,r'(?i)\bbills?\b',r'(?i)\bassent(?:s|ed|ing)?\b|\bsign(?:s|ed|ature|ing)?\b',r'(?i)\b(?:days?|weeks?|months?)\b',r'(?i)\btax|\brevenue\b|\b(?:Mr|Dr|Ms|Mrs|Miss|Sir|Hon|Prof)\b|\bdeceased\b|\bschedule of\b|[A-Z]\.[A-Z]\.']).fetchall():
  if not 320<=len(t)<=4600 or not re.search(r'(#art|#sec|#s:)',p):continue
  assert sha(t)==h
  yield dict(id=cc+str(s),a=a,prov=p,file=f,text=t,hash=h)
if __name__=='__main__':
 rs=[r for cc in TEST for r in entries(cc)]
 from collections import Counter
 print(len(rs),sum(len(r['text']) for r in rs),Counter(re.match('[a-z]+',d['id'])[0] for d in rs));print(' '.join(d['id']+':'+str(len(d['text'])) for d in rs))
 with open('stages/source','x') as f:json.dump(rs,f,ensure_ascii=False)
