# proof-id: pf-9a9b2c397c68
# not-a-proof: rewrites a status note; no claim about a law
import json,hashlib
st=json.load(open('state.json'))
quote='\n'.join('> '+l for l in st['p']['F1']['text'].splitlines() if l)
f='report.md';s=open(f).read().replace('No held state key relied on.', 'The third search used an external calendar input; the fourth uses the held state key below.').replace('rechecks all six frozen files','rechecks the first six frozen files and the two validation files').replace('ten files across all studies','ten files through study three')
i=s.index('## Calendar sources');open(f,'w').write(s[:i]+open('validation.md').read()+quote+'\n\n'+s[i:])
f='report.html';s=open(f).read();i=s.index('<h2>Earlier');open(f,'w').write(s[:i]+'''<h2>The holidays can also come first</h2>
<p>Start on Monday 22 December, as in 2031. The third day is Christmas Day. The <a href="https://www.gesetze-bayern.de/Content/Document/BayFTG-1">two public holidays</a> run straight into the weekend. Filing on Monday 29 is timely, but the reply was due on Sunday 28.</p>
<p>Holding the rules fixed over a 400-year calendar cycle, a separate count checked 14,513 December combinations of year, meeting and filing dates on working days. Exactly 113 had the conflict: 56 Wednesday and 57 Monday cases. A second check confirmed the exact set. Moving both deadlines removed every conflict. These are calendar possibilities, not predictions.</p>
'''+s[i:])
r=json.loads(open('defects.jsonl').readlines()[-1]);f='model/Cycle.lean';r.update(file=f,theorem='two_calendars',sha256=hashlib.sha256(open(f,'rb').read()).hexdigest(),candidate_id='de-wo-two_calendars',witness='Dec 20 to 27 and 22 to 29, prior day required',found_by='model/cycle.py');print(json.dumps(r),file=open('defects.jsonl','a'))
