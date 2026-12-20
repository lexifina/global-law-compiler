"""Set-join predicates. Non-temporal matches are not conclusions."""
import re
VERSION='1.0'
def norm(s):return ' '.join(s.casefold().replace('’',"'").split())
def missing(x,y,target):
 t=norm(target);return bool(t and x and y and norm(x) not in t and norm(y) not in t)
def replay(x,y,t,effective,start,end):
 return bool(effective and start and end and start<effective<=end and missing(x,y,t))
def hole(i,held):return i>=2 and i not in held and i-1 in held and i+1 in held
ENUM=re.compile(r'§§ ?[1-9][0-9]{0,3}[a-z]?(?:, [1-9][0-9]{0,3}[a-z]?){1,8} und [1-9][0-9]{0,3}[a-z]?')
def listgap(raw,s):
 if not ENUM.fullmatch(raw):return []
 nums=re.findall(r'[1-9][0-9]{0,3}[a-z]?',raw)
 if not all(n in s and n.isdecimal() for n in nums):return []
 if any(int(b)!=int(a)+1 for a,b in zip(nums,nums[1:])):return []
 return [x+'a' for x in nums[:-1] if x+'a' in s]
OFF=r'(?i)offen[cs]es?|penalt(?:y|ies)|bußgeld|strafvorschriften|trestné činy|přestupky|sankce|správní delikty'
NONE=r'(?i)short title|commencement|definitions?|interpretation|repeals?|extent|application|citation|name of act|begriffsbestimmungen|inkrafttreten|anwendungsbereich|zweck|aufhebung|vymezení pojmů|účinnost|předmět (úpravy|zákona)|základní pojmy'
PTR=r'(?i)(?:section |§ ?)[0-9]{1,4}[a-z]?(?:\([0-9]{1,3}\)| odst\. [0-9]{1,3}| abs\. [0-9]{1,3})?(?: of this act)?'
def suspect(h,raw,t):return bool(re.search(OFF,h) and re.fullmatch(PTR,raw) and re.fullmatch(NONE,t.strip().rstrip('.')))
number=re.compile(r'(?<![\w.,])[0-9]{1,7}(?![\w]|[.,][0-9])')
def diverge(x,y):
 a,b=map(norm,[x,y]);return len(a)>=40 and a!=b and len(number.findall(a))==1 and number.sub('#',a)==number.sub('#',b)
