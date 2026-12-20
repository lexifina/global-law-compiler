from pathlib import Path
import duckdb,json,hashlib
sha=lambda b:hashlib.sha256(b).hexdigest()
release=sha(b''.join(Path(x+'.py').read_bytes() for x in ['native','extras','named','month']))[:20]
d=duckdb.connect(config={'threads':2});out=[]
for s in open('named.raw'):
 x=json.loads(s);kind='Numbers and dates';place=[x[j] for j in ['cc','act','prov']]+[kind]
 if x['r']=='named S' and x['cc']=='ir' and int(x['words'][-4:])<1304:continue
 if x['cc']=='ly' and 'المالي' in x['act']:continue
 if d.execute("select count(*) from 'work/detect/ledger/all.parquet' where cc=? and act=? and prov=? and kind=?",place).fetchone()[0]:continue
 row={j:x[j] for j in 'cc unit lang act prov words url title level'.split()}
 row.update(key='rtl-month:'+sha(str((place,x['i'],x['words'])).encode())[:32],part='national',kind=kind,why=f"{x['r']} month printed day outside maximum at codepoint {x['i']}",first=None,checked=[],found_by=['script'],status='lead',evidence=sha(x['words'].encode()),detector='rtl-month',version=release,also=[],standard='v1-draft-2026-12-18T15:30Z')
 out.append(row);print(x['cc'],x['words'])
print(release,len(out));json.dump(out,open('trial-month.json','w'),ensure_ascii=False)
