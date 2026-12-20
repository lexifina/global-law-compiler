import newdet,sys,json
sys.path.insert(0,'../feeder');import draw
rows=[x for x in newdet.incoming()[1] if x['detector']=='sc754-coyear'];ks=json.load(open('../boost/scs-sc754-rank.json'))['keys'];print(len(rows),[x['key'] for x in rows]==ks,draw.ELIGIBLE,sum(x['kind'] in draw.ELIGIBLE for x in rows))
