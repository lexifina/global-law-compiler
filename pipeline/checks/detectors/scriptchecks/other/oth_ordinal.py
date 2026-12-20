import regex as re
# Dhivehi article: explicit ordinal plus genitive article noun. Bidi controls only around numeral.
o='ވަނަ';a='މާއްދާގެ';d='[\u202a\u202b\u202c ]{0,4}'
p=re.compile(r'(?<![\pL\d/.-])[0-9]{1,3}'+d+fr'(?:(?P<x>{o} {o}) {a}|{o} (?P<y>{a} {a}))(?= [()])')
def matches(t,l):
 if l!='dv':return
 for m in p.finditer(t):yield m.span('x' if m['x'] else 'y')
if __name__=='__main__':
 import json
 def line(x,y):return f'\u202a 12\u202c{x} {y} (ރ)'
 bad=[line(o+' '+o,a),line(o,a+' '+a)]
 good=[line(o,a),line(o+' '+o,a+' '+a),line(o,'އެއް')]+[x.replace('12',z) for z in ('','1/12','1.12','1112') for x in bad]+[x[:-4] for x in bad]
 assert all(len(list(matches(t,'dv')))==1 for t in bad) and all(not list(matches(t,'dv')) for t in good)
 print(json.dumps([len(bad),len(good)]))
