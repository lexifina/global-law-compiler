from filter import *
import collections,hashlib
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
func={'en':'a the an for to of according on in under shall which may and or by from into with be is are', 'lt':'į ir arba pagal už su bei kad kai dėl jeigu bet kuri yra turi nuo kaip per iki iš ne ar', 'lv':'un vai ar no kas uz pēc šo ir par līdz ja lai bet kā saskaņā arī tiek kurš ka pie'}
ph={'en':r'(?:to|of|under|from|by|in|with|on|for|at) (?:the|a|an|this|that|such|any)|(?:shall|may|should|must) (?:be|not)|in accordance with|pursuant to|as regards|referred to|provided for|with regard to|in respect of|subject to|of America|the Official Journal of|the Kingdom of|of a numbering|to in', 'lt':r'(?:pagal|dėl|į) (?:šio|šios|šį|šią)|taip pat|turi būti|iki šio|nustatyta tvarka|aplinkos ministro|šilumos izoliacijos', 'lv':r'saskaņā ar|ir tiesības|kā arī|attiecībā uz|par šo|šajos noteikumos|līdz ar|kas [a-zāčēģīķļņšūž]+|nedrīkst būt|[a-zāčēģīķļņšūž]+ iespējams veikt|decentralizētajās? kanalizācijas|un [a-z]+ teritorijām|[a-z]+ dalītu savākšanu'}
def matches(t,l):
 if l not in func:return
 for m in fast.finditer(t):
  a,b=m.span();z=m[0];w=m[1];ctx=t[max(0,a-80):b+80]
  if min(a,len(t)-b)<5 or t.count(z)!=1 or not (t[a-2].isalpha() or t[a-2]==",") or t[a-1]!=' ' or t[b]!=' ' or not t[b+1].isalnum():continue
  if re.search(r'[\t|│¦‖#_\f]| {3}|\n | \n',ctx):continue
  if w=="to in" and not t[:a].endswith("referred "):continue
  if w=="of America" and not t[:a].endswith("United States "):continue
  if not w:
   if not any(z==x+x for x in func[l].split()):continue
   yield a,b,1
  elif re.fullmatch(ph[l],w) and z.endswith(w):yield a,b,3
  elif w in func[l].split() and z.endswith(w) and (len(w)==1 or len(z)>len(w)*2+1):yield a,b,2
if __name__=='__main__':
 hits=[];cnt=collections.Counter()
 for f in ['in.gz','in2.gz']:
  for line in gzip.open(f):
   part,u,h,act,i,t=json.loads(line);cnt[u[:2]]+=1
   for a,b,n in matches(t,'en' if u=='eu' or u.startswith('eu-') else u[:2]):hits.append([part,u,h,act,i,sha(t),a,b,n,t[a:b]])
 hits.sort(key=lambda x:(x[0]!='national',x));json.dump(hits,open('hits.json','w'));print(cnt,len(hits),collections.Counter(h[-1] for h in hits).most_common(40))
