from pathlib import Path as P
import re,json,gzip
code=P('proofs/register/smt.py').read_text().split('with open(')[0]
code=code[:code.index(' raw=p')] + ''' raw=p.read_text();nation='nation'in str(p);decl=raw.split('(push)')[0] if '(push)'in raw else '';file=p.with_suffix('.out')
 if nation:answers=re.findall(r'^'+p.name+r' (sat|unsat|unknown)',(p.parent/'verify.out').read_text(),re.M)
 else:answers=re.findall("'(sat|unsat|unknown)'",file.read_text())
 for i,m in enumerate(re.finditer(r'(?:(?<=\\(push\\)\\n)|(?<=\\(reset\\)\\n)|\\A)(?:\\(declare[^\\n]+\\n)*\\(assert[\\s\\S]*?(?=\\n\\(check-sat)',raw,re.M)):
''' + code[code.index('  label='):]
code=code.replace("f=z.parse_smt2_string(decl+'\\n'+m[0])[0]","form=list(z.parse_smt2_string(decl+'\\n'+m[0]));f=z.And(*form)").replace('and constants(v)','and (constants(v) or any(z.is_true(c)or z.is_false(c)for c in v.children()))')
exec(code)
D=P('proofs/register');book={}
with (D/'additional.jsonl').open('w')as o:
 for sub in ['nation/ev','intl']:
  for p in sorted(P('formal-wave/wlform-'+sub).glob('*.smt2')):
   family='nation:'+p.stem[:-1] if sub!='intl'and p.stem!='hours'else sub.split('/')[0]+':'+p.stem
   items=list(inspect(p));assert len(items)==p.read_text().count('(check-sat)'),p
   for x in items:
    x['family']=family;print(json.dumps(x),file=o)
    if x['output'] and x['output']!=x['r']:print('DIFF',p,x['i'])
   book.setdefault(family,[]).extend([re.sub(r'\(declare.*\n','',x['formula']).strip().replace('\n',' ')for x in items[:6]])
for x in map(json.loads,gzip.open(D/'compose1.gz')):
 k='v1:'+x['q']['kind']; arr=book.setdefault(k,[])
 if len(arr)<2: arr.append(str([e[1]for e in x['q']['test']])[:450]+' '+str(x['target'])[:150])
(D/'extra.txt').write_text('\n'.join(k+'\t'+' ; '.join(v) for k,v in book.items())+'\n')
