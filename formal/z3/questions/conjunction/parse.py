"""Narrow extraction on pinned kit subjects. No legal inference from declined grammar."""
import json,re,hashlib,pathlib,time
P=pathlib.Path
SHA='fb1641cba7bde206771d12192ba6e46b8a82324b3abf7922fd556b982a529726'
def sha(b):return hashlib.sha256(b).hexdigest()
def read():
 b=P('held').read_bytes();assert sha(b)==SHA
 data=json.loads(b);assert all(sha(p['text'].encode())==p['hash'] for p in data);return data
# match a whole linked construction, not an unscoped numeric window
preset=[
('charge',r'Anyone arrested or detained on a criminal charge shall be brought (?P<fast>promptly) before a (?P<a>judge or other officer authorized by law to exercise judicial power) and shall be entitled to trial',()),
('custody',r'Every person who is arrested and detained in custody shall be produced before the (?P<a>nearest magistrate) within a period of (?P<h>twenty[- ]four) hours of such arrest,? excluding the time necessary for the journey from the place of arrest to the court of the magistrate,? and no such person',
 ('Nothing in clauses (1) and (2) shall apply','is an enemy alien; or','detained under any law providing for preventive detention')),
('suspicion',r'A person who is arrested, restricted or detained— \(a\) for the purpose of bringing him before a court in execution of an order of a court; or \(b\) upon reasonable suspicion of his having committed or being about to commit a criminal offence under the laws of \w+, and who is not released, shall be brought before a (?P<a>court) within (?P<h>forty-eight) hours after the arrest, restriction or detention\.',()),
('suspicion',r'A person arrested or detained— \(a\) for the purpose of bringing him or her before a court in execution of an order of a court; or \(b\) upon reasonable suspicion of his or her having committed or being about to commit a criminal offence under the laws of \w+, shall, if not earlier released, be brought to (?P<a>court) (?P<fast>as soon as possible) but in any case not later than (?P<h>forty-eight) hours from the time of his or her arrest\.',()),
('alleged',r'Any person who is arrested or detained— \(a\) for the purpose of bringing him or her before a court; or \(b\) for an alleged offence; and who is not released must be brought before a (?P<a>court) (?P<fast>as soon as possible) and in any event not later than (?P<h>forty-eight) hours after the arrest took place or the detention began, as the case may be, whether or not the period ends on a Saturday, Sunday or public holiday\.',('unless their detention has earlier been extended by a competent court',)),
('procedure',r'Every person held in custody, detained or otherwise deprived of personal liberty shall be brought before the (?P<a>judge of the nearest competent court) according to procedure established by law and shall not be further held',()),
]
right=r' has the right— [^\n]{1,700}? to be brought before a (?P<a>court) (?P<fast>as soon as reasonably possible), but not later than— \(i\) '
preset.extend([
('entitlement',r'An arrested person'+right+r'(?P<h>twenty-four) hours after being arrested; or \(ii\) if the twenty-four hours ends outside ordinary court hours, or on a day that is not an ordinary court day, the end of the next court day;',('at the first court appearance',)),
('accused right',r'Everyone who is arrested for allegedly committing an offence'+right+r'(?P<h>48) hours after the arrest; or \(ii\) the end of the first court day after the expiry of the 48 hours, if the 48 hours expire outside ordinary court hours or on a day which is not an ordinary court day;',('at the first court appearance after being arrested',))])
def translate(p):
 t=p['text'];words=list(re.finditer(r'\S+',t));s=' '.join(w[0] for w in words);idx=[i for w in words for i in range(w.start(),w.end()+1)]
 out=dict(id=p['id'],sha=p['hash'],code='?',why='unsupported language, syntax or conditions')
 ms=[(kind,m,checks) for kind,rx,checks in preset for m in re.finditer(rx,s,re.I) if all(k.lower() in s.lower() for k in checks)]
 if len(ms)!=1:return out
 kind,m,checks=ms[0];fields=m.groupdict();h=fields.get('h','').replace(' ','-');a=fields['a'];f=fields.get('fast')
 out.update(code='Y',why=kind,audience=('A' if 'or other' in a else 'J' if 'judge' in a else 'C'),audienceText=a,time={'twenty-four':24,'forty-eight':48,'48':48}.get(h,'law' if kind=='procedure' else 'qualitative'),prompt=bool(f),speed=f,anchors=[])
 for start,end in [m.span()]+[re.search(re.escape(c),s,re.I).span() for c in checks]:
  i,j=idx[start],idx[end-1]+1;out['anchors'].append([i,j,t[i:j]])
 return out
