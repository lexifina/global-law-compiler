import sys,re
sys.path.insert(0,'.')
from probe_english import nontax,c
subject='(?i)elect|parliament|assembl|council|vote|ballot|president|referend|constitution|senat|local-government|municipal'
ages='(?i)years? of age|age of |years? old|aged |attained.*years|completed.*years|years? or (over|above)'
status='(?i)elect|parliament|assembl|council|vot|ballot|president|referend|senat|candidate|member|nomina'

def candidates(cc):
 return c.execute(f"""select act_id,prov_id,file,text from '../../index/{cc}/provisions.parquet' where regexp_matches(act_id,?) and not regexp_matches(act_id,?) and not regexp_matches(text,?) and regexp_matches(text,?) and regexp_matches(text,?) order by act_id,seq""",[subject,nontax,r'(?i)\btax|\brevenue\b|\bpension|\bborn on (\d|the)|\bmarried|P\.O\.',ages,status]).fetchall()
if __name__=='__main__':
 for cc in sys.argv[1:]:
  try:l=candidates(cc)
  except Exception as e:print(cc,str(e)[:100]);continue
  print(cc,len(l),len({t[0] for t in l}),sum('constitu' in t[0] for t in l),sum(len(t[-1])<1200 for t in l))
