"""The five groups. Independent of method, status, and scope."""
groups={
 'Text':['List numbering','Wording','Repeated word','Punctuation','Numbers and dates','Outdated name','Staff totals','Missing words in parallel clauses','Missing words by comparison','Earlier list search','Earlier wording search','Earlier search across writing systems'],
 'References':['Changed power','Changed public body','Dead references','Wrong references','References to inactive European law','Missing local references'],
 'Logic':['Contradictions','Gaps in coverage','Gaps and overlaps in ranges','Past expiry'],
 'Boundary':['Constitutional questions','Local powers','Treaties','European rules'],
 'Implementation':['Language differences','Unapplied change','Differences in implementation']}
family={k:g for g,ls in groups.items() for k in ls}
# No assigned type in older rejected exploration trials. Do not invent one.
family['Exploration']=None
other='Other, to classify later'
family[other]=None

def apply(s):
 active=set()
 def mark(k,v):v['family']=family[k];active.add(k)
 for t in s['table'].values():
  for k,v in t['rows'].items():mark(k,v)
 for name in ['mapping','decisions']:
  for v in s[name]:mark(v['type'],v)
 for data in (s['scan'],s['ranked'],s['top_100'],s['matched']['results']):
  for k,v in data.items():mark(k,v)
 # Numeric method maps (e.g. would_catch) keep only method fields; use this index there.
 for k in s['method_counts']['by_type']:assert k in active
 s['families']={k:family[k] for k in sorted(active)}
 s['family_note']='The groups describe the question, not the method. Exploration has no assigned type; these older rejected tests are not classified. An inactive reference is a link, not a clash with higher law.'
if __name__=='__main__':
 import json
 from collections import Counter
 s=json.load(open('page/stats.json'));apply(s);print(Counter(s['families'].values()))
