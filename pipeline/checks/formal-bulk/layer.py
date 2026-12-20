"""Use the same aggregation code for the additional layer; never implicitly add its provisions."""
from pathlib import Path
import json,os

def extend(core,aggregator):
 root=Path.cwd()
 if not Path('../extra/qa/current.json').exists():return
 try:
  os.chdir('../extra');types,info=aggregator();core['extension']=info
  core['facts']['rows']+=info['rows'];core['facts']['definition']+=' plus supplemental V4 primitive events, not deduplicated with earlier versions'
  for t in types:
   t['cpu_s_million_screened']=round(t['cpu_hours']*3600e6/t['screened'],3)
   t['stage']='post hoc supplement; not independent of previous blind measurements'
  core['types'].extend(types)
 finally:os.chdir(root)
 if Path("../extra/qa/post.json").exists():
  doc=json.load(open("../extra/qa/post.json"));core["post_panel"]=doc
  for t in types:
   k=t["type"]
   if k in doc.get("additional",{}):
    t.update(doc["additional"][k]);t["abstain_when_applies"]=round(1-t["share"],5)
 if not Path('../literal/qa/current.json').exists():return
 try:
  os.chdir('../literal');types,info=aggregator();core['literal']=info
  core['facts']['rows']+=info['rows'];core['facts']['definition']+=' plus supplemental V5 primitive events, not deduplicated with earlier versions'
  for t in types:
   t['cpu_s_million_screened']=round(t['cpu_hours']*3600e6/t['screened'],3)
   t['stage']='post hoc supplement; not independent of previous blind measurements'
  core['types'].extend(types)
 finally:os.chdir(root)
 if Path("../literal/qa/post.json").exists():
  doc=json.load(open("../literal/qa/post.json"));core["literal_panel"]=doc
  for t in types:
   k=t["type"]
   if k in doc.get("additional",{}):
    t.update(doc["additional"][k]);t["abstain_when_applies"]=round(1-t["share"],5)
 if Path('../literal/qa/inventory.json').exists():
  data=json.load(open('../literal/qa/inventory.json'))
  if data['receipt']==json.load(open('../literal/qa/current.json'))['sha256']:
   info['inventory']={k:v for k,v in data.items() if k!='checks'}
   info['inventory']['scope']='Act occurrence census checked against a fresh regex search on indexed text; supplied head count and exact spelling, not semantic use, scope or legal completeness.'

 if Path('blind/union.json').exists():core['blind']['union']=json.load(open('blind/union.json'))
