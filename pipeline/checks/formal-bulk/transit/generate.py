from pathlib import Path as P
s=P('../locus/wide.py').read_text().replace('route6','route7').replace("'6.0'","'7.0'")
a=s.index(' for j,');b=s.index('  r.reg',a);s=s[:a]+''' for j,(k,n,m) in enumerate([('pin','Literal pointer and parsed locator','tree'),('head','Duplicate initial unquoted term','tree'),('written','Word and digits for time unit','script'),('change','Strict announced direction','script'),('corridor','Integer span with trailing measure','script'),('steps','Neighbouring measured spans','script'),('year','Civil-year width against another date','script'),('expiry','Calendar day in cut-off expression','script')]):
'''+s[b:];s=s.replace("('locus','lexicon')","('pin',)");compile(s,'wide.py','exec');P('wide.py').write_text(s)
