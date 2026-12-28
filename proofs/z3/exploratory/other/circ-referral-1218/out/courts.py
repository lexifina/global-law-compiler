# proof-id: pf-564ad1fcf9e8
# not-a-proof: counts court decisions that cite certain articles; a search over a collection, no claim about a law
# Run in scratch. Only aggregate counts, no decision text or parties retained.
import subprocess,csv,io,tarfile,re,collections
pass  # a local setup line (host or path) is not published
pass  # a local setup line (host or path) is not published
rows={r['file'] for r in csv.DictReader(io.StringIO(meta.decode())) if r['date']>='2011-09-01' and re.fullmatch(r'(text/CETATEXT[0-9]+|ariane-[0-9-]+)\.txt',r['file'])}
print('indexed files from 2011-09-01',len(rows),flush=True)
pass  # a local setup line (host or path) is not published
# feed filenames concurrently without holding texts on disk
import threading
def feed():
 p.stdin.write(('\n'.join(sorted(rows))+'\n').encode());p.stdin.close()
t=threading.Thread(target=feed);t.start()
c=collections.Counter()
with tarfile.open(fileobj=p.stdout,mode='r|') as tar:
 for f in tar:
  rows.remove(f.name)
  x=' '.join(tar.extractfile(f).read().decode().lower().replace('’',"'").split())
  c['read']+=1
  for label,regex in [('education',"code de l'éducation"),('agricultural','enseignement agricole'),('change',"changement de voie d'orientation"),('main',r'\bd\.? *341 *[-‐‑–] *(?:7|16)\b'),('health',r'\br\.? *6156 *[-‐‑–] *(?:6|30)\b')]:
   if re.search(regex,x):
    c[label]+=1
    if label=="main":
     for code in re.findall(regex+r" (?:du |de la partie réglementaire du )(code [a-zà-ÿ' -]{1,45})",x):
      if code.startswith("code "): c["immediate code reference"]+=1
     if "éducation" in x or "scolair" in x or "enseignement" in x or "lycée" in x:c["main+school-term"]+=1
     for code in ["code du travail","code de la sécurité sociale","code rural","code forestier","code de la consommation","code du tourisme","code de l.environnement","code monétaire et financier","code de la défense","code de la santé publique","code du sport"]:
      if re.search(regex+" (?:du |de la partie réglementaire du )"+code,x):c["main+"+code]+=1
    if "code de l'éducation" in x:c[label+'+education']+=1
    if 'enseignement agricole' in x:c[label+'+agricultural']+=1
assert p.wait()==0 and not rows
t.join();print(sorted(c.items()))
