from retake import *

def take(cc,ords):
 assert len(ords)<=20 and len(ords)==len(set(ords))
 rows=packets(cc,ords); q=dataset(cc)[2];
 assert list(rows)==ords
 for u in rows.values():
  t=u['text'];assert not re.search(r'(?i)podpis|karabin|podatek|podatk|nazwisko|imię|sygnatura|onderteken|belasting|dividend|president van|handtekening|wethouder|persoonlijke|directeur|adres',t)
 obj={'anchors':[i for i in q['rows']if i['ordinal']in ords], 'raw':{str(k):v for k,v in rows.items()}}
 f=pathlib.Path(cc.upper()+'-input');assert not f.exists(); tmp=f.with_suffix('.new');tmp.write_text(r.dump(obj));assert json.load(tmp.open())==obj
 print(f,H(tmp.read_text()),flush=True);tmp.rename(f)
if __name__=='__main__':take(sys.argv[1],list(map(int,sys.argv[2:])))
