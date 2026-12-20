from audit import *
import priority as pr

def excerpt(x):
    h,_,s=x['clip'].partition(' | '); k=x['k']
    if k=='seq':
        return h+' | '+' / '.join(v[:28]+('…' if len(v)>28 else '') for v in s.split(' / '))
    if k=='dup': pt=s.find(h); extra=len(h)
    if k=='par':
        u=pr._unpaired(s)[int(h.startswith('closing'))];pt=u[0] if u else -1;extra=1
    if pt<0:return h+' | '+s[:130]+('…' if len(s)>130 else '')
    i=max(0,pt-71);j=pt+extra+71
    return h+' | '+('⁝' if i else '')+s[i:j]+('⁝' if len(s)>j else '')
if __name__=='__main__':
    a=inputs();outcomes(a);d=draw(a)
    votes=''.join(Path('audit.txt').read_text().split());assert set(votes)<=set('YNU')
    start,n=map(int,sys.argv[1:]);assert len(votes)+1==start,(len(votes),start)
    print(len(d),start,min(len(d),start+n-1))
    for i,x in enumerate(d[start-1:start+n-1],start):print(i,x['k'],x['lang'],excerpt(x))
