import sys,re,subprocess,pathlib
def run(buf):return subprocess.run([*sys.argv[1:],'--stdin'],input=buf,capture_output=True,timeout=10,text=True)
s=pathlib.Path('Poison.lean').read_text();a=run(s)
if a.returncode:raise ValueError(a.stdout)
ind=[]
def mutate(x):
 t=x[0];ind.append(1+s.count('\n',0,x.start()))
 return t.replace('= true :=','= false :=') if '= true :=' in t else t.replace('= false :=','= true :=')
u=re.sub('^example.*',mutate,s,flags=re.M)
b=run(u);err=list(map(int,re.findall(r'^<stdin>:(\d+):\d+: error.*decide',b.stdout,re.M)))
if not b.returncode or len(ind)!=10 or err!=ind:raise ValueError((err,ind,b.stdout[:800]))
print('clean',len(ind),'rejected',len(err),err)
