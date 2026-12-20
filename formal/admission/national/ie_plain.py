from ie_bind import *
import re
b=pathlib.Path('IE-copy').read_bytes();check(sha(b)=='d0c8a7aa9196415728ea22dd0ecd5af576f15eeeed35eabcb9c582039eaf11a0','copy')
text=load()['text'];source=text.encode(); ranges=[];last=0
for m in re.finditer(rb'^(\d+) (\d+) ([0-9a-f]{64})$',b,re.M):
 i,k=map(int,m.groups()[:2]);check(i==last<k and sha(source[i:k])==m[3].decode(),'range');ranges.append((i,k)); last=k
check(last==len(source) and len(ranges)==9,'parts')
for role,s,j,r,l,e in sites(1,text):check(sum(a<=l and e<=b for a,b in ranges)==1,'parts')
check(ranges[2]==(1721,2016),'rule'); print('matched ranges',len(ranges),'anchors',len(anchors))

def parse(s):
 # Exact punctuation and guards; no free default.
 m=re.fullmatch(r'2\. The provisions of this Resolution shall become immediately effective when Governors exercising not less than (two-thirds) of the total voting power representing not less than ([1-9][0-9]?) percent of the subscribed shares of the capital stock of the Agency shall have voted in favour of this Resolution\.\n\n',s)
 check(m is not None,'form');return {'two-thirds':(2,3)}[m[1]],(int(m[2]),100)
s=source[slice(*ranges[2])].decode();v,h=parse(s);check(v==(2,3) and h==(55,100),'both')
# Price and sum using whole cents.
check(78559*10000==785590000 and 281*10000==2810000 and 2810000*1082==3040420*1000,'price')
a,c=[3040420*p//100 for p in (1765,8235)]
check(a+c==304042000 and (a+50)//100==536634 and (c+50)//100==2503786,'split');print('cents plain',a,c)
