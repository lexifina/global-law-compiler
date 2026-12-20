from pathlib import Path as P
import json
s=P('../transit/wide.py').read_text().replace('route7','route8').replace("'7.0'","'8.dev'")
a=s.index(' for j,');b=s.index('  r.reg',a);s=s[:a]+''' for j,(k,n,m) in enumerate([('inside','Locally anchored child in displayed list','tree'),('home','Local literal in held same-act heads','tree')]):
'''+s[b:];s=s.replace("('pin',)","('inside','home')").replace("m+' Lean'","m").replace("self.stream.write(compact([fp,k,l,act,i,seq,path,None,None,F]))","if F:self.stream.write(compact([fp,k,l,F]))")
compile(s,'wide.py','exec');P('wide.py').write_text(s);P('install.py').write_text(P('../transit/install.py').read_text().replace('route7','route8'))
# Pin previous line parser and ordinal decoder without importing unrelated code.
s=P('../locus/route6.py').read_text();s=s[s.index('child=re.'):s.index('matchpair=re.')];P('children.fragment').write_text(s)
names='gb gb-uk-publisher-originals us-ca us-tx ie nz au ca sg jm za gb-lex-uksi pt br fr es mx pl'.split()
xs={x['unit']:x for p in sorted(P('../snapshot').glob('b???.json')) for x in json.load(p.open()) if x['unit'] in names};assert len(xs)==len(names)
for k,n in enumerate(names):P('p%02d.json'%k).write_text(json.dumps([xs[n]],sort_keys=True))
print(len(xs),sum(sum(x['levels'].values()) for x in xs.values()))
