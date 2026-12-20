import re,hashlib,random,json,datetime
H=lambda b:hashlib.sha256(b).hexdigest()
name='sc497-form';release='20261219.1';seed=497190420
unit='in-sebi-dated-consolidations'
place='Schedule E [See regulations 7D and 7E], Form for Informant’s Reward Claim, IV Declaration by Informant, F'
end='358. (1) The Indian Penal Code is hereby repealed.'
def hit(a,b,t,r):
 if not r.startswith(end) or b.count(t)!=1:return
 date=a.split('-as-amended-')[-1]
 try:D=datetime.date.fromisoformat(date)
 except ValueError:return
 if not datetime.date(2024,7,1)<D<=datetime.date(2026,12,14):return
 if not all(x in b.split('\n---\n')[0] for x in ['issuer: "Securities and Exchange Board of India"','version_date: "'+date+'"','source_document_type: "issuer consolidation"']):return
 if b.count('SCHEDULE E')!=1:return
 z=' '.join(b.split('SCHEDULE E')[1].split())
 if not z.startswith('[See regulations 7D and 7E] Form for Informant’s Reward Claim ') or z.count('IV DECLARATION BY INFORMANT')!=1:return
 iv,sep,_=z.split('IV DECLARATION BY INFORMANT')[1].partition('V CERTIFICATE BY LEGAL REPRESENTATIVE')
 if not sep or iv.count(' F. I/we declare')!=1 or re.search(r'(?i)omit|formerly|substitut|previous|repeal|before (?!the reward is paid)|prior to|until|deleted',iv):return
 m=re.search(r'Section\s+182 of the Indian Penal Code, 1860 \(45 of 1860\)',t)
 if not m or b.count(m[0])!=1:return
 if 'I/we may be subject to action under securities laws as well as '+' '.join(m[0].split())+' and ineligible' in iv.split(' F. I/we declare')[1]:return m[0]
def key(a,w):return 'informant:'+H(('in|'+a+'|'+place+'|'+ ' '.join(w.split())).encode())[:32]
def draw(frame):return dict(seed=seed,frame=frame,sample=random.Random(seed).sample(sorted(frame),min(1,len(frame))),metric='both normal readers yes; no replacement; no bulk; developer inspected prospect')
