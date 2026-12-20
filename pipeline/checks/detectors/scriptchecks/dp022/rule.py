import re
# First full calendar year after repeal. Publication is a screen, not commencement evidence.
targets={'wet bescherming persoonsgegevens':(2019,'wet/2018/144#art:51'),
'wet openbaarheid van bestuur':(2023,'wet/2021/499#art:10-1'),
'wet algemene bepalingen omgevingsrecht':(2025,'wet/2020/172#art:3-1'),
'wet ruimtelijke ordening':(2025,'wet/2020/172#art:3-1')}
ref=re.compile(r'\b(?:'+ '|'.join(targets)+r')\b',re.I)
history=re.compile(r'overgangs|ingetrokken|intrekking|vervallen|voorheen|destijds|historisch|wijziging|oud recht|oude recht|voor de inwerking|vóór|zoals (?:die )?gold|tot 1 (?:mei|januari)|vervangen|vroeger|afgehandeld|toelichting|voor 1 januari|voor 1 mei|eerder verleend|gewezen|oude wet|ten tijde|invoeringswet|grandfather',re.I)
hook=re.compile(r'\b(?:artikel(?:en)?|art\.|krachtens|overeenkomstig|ingevolge|grond van|bedoeld in|volgens|conform|in acht[n ]|als bedoeld|gelet op|toepassing|op basis van|in de zin van|opgenomen in|voldoen aan|verplicht|van toepassing|met toepassing van)\b',re.I)
def detect(year,title,t):
 if history.search(title) or len(t)>5000:return
 for m in ref.finditer(t):
  q=m[0].lower();y,p=targets[q]
  if year<y:continue
  a,b=m.span();local=t[max(0,a-400):b+400]
  if history.search(local) or re.search(r'\b(?:19|20)\d\d\b',local) and any(int(n)<y for n in re.findall(r'\b(?:19|20)\d\d\b',local)):continue
  before=re.split(r'[;!?]|\.\s+[A-Z]',t[max(0,a-155):a])[-1]
  after=t[b:b+95].split(';')[0]
  if hook.search(before) or re.match(r'\s*(?:\(\w+\)\s*)?(?:is van toepassing|verplicht|schrijft voor|wordt toegepast)',after,re.I):
   yield m[0],p
