from frame import *
for cc in sys.argv[1:]:
 bad=json.load(open('pilot1/'+cc+'.audit.json'));good=co.defaultdict(Counter)
 for e in map(json.loads,gzip.open('pilot1/'+cc+'.gz','rt')):
  if e.get('verdict')=='same':good[e['celex']][e['aid']]+=1
 print(cc,len(bad),', '.join('%s:%s/%s/%s'%(e['celex'],e['observed'],e['adopted'],len(set(good[e['celex']])-{e['aid']})) for e in bad if e['title_date']==e['adopted']))
