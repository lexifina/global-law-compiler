from deps.shared import *
# Phrase grammar. Cut branches on sentential punctuation and paired conjunctions.
G={}
for label,text in {
'D':'these those estos estas aquellos dieses diesen jene celui cette tales dichas dichas даний тих його the a an this these those any each every such no that el los la las un una los das den die der dem des ein eine dieser le les cette cet ces du aux il lo gli una uma os o as da dos het deze een az ezen minden на цей هذا هذه تلك ذلك أي المادة هذا da odredbe tersebut setiap',
'P':'sous entre del pokraj do kod nekih tegen cu asupra sub asupra της για της по στην sub of from for in at by to under on over against with within without according pursuant between during concerning including through before after über von nach mit durch auf gemäß für zu bei im bis seit aus en de del a para por con sin al entre durante sin ante sobre hasta com pelo pela em sur dans par pour avec au sous à hors dès chez in di dal degli della nei per su tra van bij te voor met door tot op aan uit naar na od do u iz za po nad podle při se v k ve podle w z przez od do na sipas nga në për me tek prej din prin la cu pentru privind pe la κατά του στον σε üzerinde için göre olarak üzere kepada dengan menurut terhadap tentang dari pada dalam berdasarkan sesuai için içinde في إلى الى من عن على خلال بموجب بمقتضى بشأن وفق وفقا بما باستثناء دون на за од от до для из у по при согласно пред к во со согласно за да',
'C':'and or nor but und oder sowie als et ou mais e o y o u ni pero sino ed oppure ovvero of en noch és vagy továbbá ja tai sekä että ning või ja ega ile ve veya ya atau dan maupun serta tetapi dhe ose și sau i ili te albo lub oraz a nebo a aj alebo in ali ή και و أو او ثم في حين واذا и или а либо нити ако те да или како',
'M':'shall must may can should would could will is are has have was were est sont sera seront doit doivent será serán debe deberán es son poderá deverão deve são ist sind muss kann wird werden hat deberá puede può deve sono moet kan zijn zal mempunyai dapat harus wajib berhak بوده يكون يجب يجوز',
}.items():
 for word in text.split():G[word]=label
class Branch:
 def __init__(self,w,a):
  self.w=w;self.a=a;self.parts=[];start=0
  for i,x in enumerate(w):
   if i and G.get(x) in ['P','M','C'] and w[i-1]!=x:self.parts.append((start,i));start=i
  self.parts.append((start,len(w)))
 def roles(self):
  for lo,hi in self.parts:
   for i in range(lo+1,hi):
    x=self.w[i];tag=G.get(x)
    if not tag:continue
    if x==self.w[i-1] and (len(x)>1 or (x in 'eyouو' and lo>0 and hi<len(self.w))):
     s=93 if x not in amb else 68
     if x in ('that','had','si','die','der','que','se','من','على'):s=47
     yield alarm(s,self.a,i,f'The same {dict(D="determiner",C="link",P="relation",M="auxiliary")[tag]} repeats inside one phrase. Look for two distinct attachments.','extra')
   if hi-lo==1 and hi<len(self.w) and G.get(self.w[lo])=='M' and self.w[lo] in ('shall','must','may','will') and self.w[hi] in ('is','are','was','were'):
    yield alarm(82,self.a,hi,'A finite verb starts a new group where the preceding modal requires a base form.','wrong')
def detect(d,t):
 by=C.defaultdict(list)
 for w,a in runs(t):
  br=Branch(w,a);yield from br.roles()
  # siblings may cross punctuation or a list label, never across a packet
  for i in range(2,len(w)-1):
   left=tuple(w[i-2:i]);key=left+tuple(w[i:i+2]);by[key].append((a,i,None))
   if i+2<len(w) and G.get(w[i]):by[left+tuple(w[i+1:i+3])].append((a,i,w[i]))
 for key,nodes in by.items():
  if len(nodes)<2:continue
  freq=C.Counter(y for a,i,y in nodes)
  if None not in freq or len(freq)!=2:continue
  word=next(y for y in freq if y)
  if word in ('no','any','each','all','may','must','shall','or','and','ou','y','e'):continue
  for a,i,y in nodes:
   if y is None and freq[word]>=freq[None] and key[1]!=key[2] and word not in key[1:3]:
    yield alarm(96 if freq[word]>=2 and freq[None]==1 else 72,a,i,'A parallel branch has a function word at this seam between the same two pairs of words.','missing',repair=word,parallels=freq[word])
   if y and word in key[1:3]:yield alarm(99,a,i,'Another branch joins these same flanks without a repeated leaf.','extra')
