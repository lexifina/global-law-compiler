"""Stream the held official register manifest; never retain articles or unfiltered titles."""
from guard import *
from collections import Counter
import datetime
want='7cd33e9dfce273cacb88d19b3f81bede9944f47064c75f6be94273dae33fe878'
h=hashlib.sha256();reg={};n=Counter();sources=Counter()
for i,b in enumerate(sys.stdin.buffer):
 if i>=40852:continue
 if not i%1000:clear()
 h.update(b); x=json.loads(b); k=x['celex']
 if not re.fullmatch('3(?:19|20)[0-9]{2}[RL][0-9]{4}',k):n['kind']+=1;continue
 t=x['title'] or '';d=x['dates']['adopted'];url=x['official_url'] or ''
 if not t or not url.startswith('https://eur-lex.europa.eu/') or screen(' '.join([t,url,x.get('text_file') or ''])):n['scope']+=1;continue
 if not d or not x.get('date_source') or x.get('date_note'):n['date']+=1;continue
 datetime.date.fromisoformat(d)
 assert k not in reg and len(x['sha256'])==64
 reg[k]=[d,x['sha256'],hashlib.sha256(b).hexdigest(),url,x['date_source']]
 n['ok'+k[5]]+=1;sources[x['date_source']]+=1
print(i+1);print(h.hexdigest(),n,sources.most_common(3));assert h.hexdigest()==want and sum(n.values())==40852
Path('reg.json.new').write_text(json.dumps(dict(hash=want,summary=n,reg=reg)));Path('reg.json.new').replace('reg.json')
