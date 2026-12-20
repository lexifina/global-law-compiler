"""Stage one limited Irish citation for validation (not a vote)."""
from frame import *
rows=json.loads(Path('candidate.json').read_text());outs={k:[] for k in ['send','ext','trace']}
D,=[d for d in rows if d['loc']['cc']=='ie'];d=D['loc'];e=D['edge'];cc=d['cc'];k='nc-01';w=d['words'];url=D['url'];target=e['celex'];title=D['title'];s=H(w)
assert d['level']=='acts' and d['prov'].endswith('#sec:14') and d['b']-d['a']==len(w) and w=='Directive 93/22/EEC of 20 May 1993' and title=='Council Directive 93/22/EEC of 10 May 1993 on investment services in the securities field'
assert D['source_title']=='Investment Intermediaries Act, 1995' and target=='31993L0022' and e['title_number'] and e['adopted']==e['title_date']=='1993-05-10'
assert D['audit']==sha('pilot1/ie.audit.json') and e in json.loads(Path('pilot1/ie.audit.json').read_text())
q=json.loads(Path('pilot1/ie.json').read_text());assert all(sha(k)==v for k,v in q['version'].items());assert H(d['act'])==e['aid'] and H(d['prov'])==e['src'][0] and H(url)==e['url_sha'] and (d['a'],d['b'])==(e['start'],e['end'])
assert not screen(' '.join([url,w,title,*map(str,d.values())]));assert not g.reject(dict(k='link',cc=cc,unit=cc,act=d['act'],title=D['source_title'],url=url,evidence=w))
ban=json.loads(Path('skip.json').read_text());assert [cc,e['aid']] not in ban['acts'] and target not in ban['targets']
z=H(json.dumps([k,d['part'],d['unit'],d['act'],d['prov'],d['a'],d['b'],s],separators=(',',':')));tag='dates-'+z[:20]
why=f"{D['source_title']}, s.14. Held heading: {title}. Is the quoted date inconsistent with the adoption date for this exact directive? Consider another date, amendment or printing; no conclusion about legal effect."
outs['send'].append(dict(tag=tag,group=tag,k=k,cc=cc,lang=d['lang'],clip='[['+w+']]',why=why,url=url,priority=1))
outs['trace'].append(dict(**d,tag=tag,k=k,url=url,score=1,sha=s,why=why,target=target,support='title-supported',source_title=D['source_title'],source_sha=e['src'][1],source_sig=q['sig'],adopted=e['adopted'],observed=e['observed'],title=title,other_act_controls=D['n'],register='Publications Office Cellar register snapshot 2026-12-11, metadata.jsonl first 40852 rows',register_url='https://publications.europa.eu/webapi/rdf/sparql',register_file=D['reg_file'],register_line=e['register_sha'],audit=D['audit']))
outs['ext'].append(dict(**d,src=tag,tag=tag,key='dates:'+z,evidence=s,url=url,why=why,kind='Conflicting act dates',status_before='flag',family='References',detector=k,method=['script','comparison'],version='dates-1.0-cellar',trace='../goal-climb/dates.trace.json#/0',limited=True,verified=True,target_checked=False,conflict=False))
for f,arr in outs.items():
 out=Path('dates.'+f+'.json');assert not out.exists();out.write_text(json.dumps(arr,ensure_ascii=False));print(f,sha(out))
print(z)
