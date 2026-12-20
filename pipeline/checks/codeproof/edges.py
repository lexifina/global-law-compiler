from view import *
def edges(x):
    b=excerpt(x);s=x['clip'].partition(' | ')[2]
    if x['k']=='par':
        if b.endswith('⁝'):b+=s[-37:]
        if ' | ⁝' in b:b=b.replace(' | ⁝',' | '+s[:30]+'⁝')
    return b
if __name__=='__main__':
    a=inputs();outcomes(a);d=draw(a)
    votes=''.join(Path('audit.txt').read_text().split());assert set(votes)<=set('YNU')
    start,n=map(int,sys.argv[1:]);assert len(votes)+1==start,(len(votes),start)
    for i,x in enumerate(d[start-1:start+n-1],start):print(i,x['k'],x['lang'],edges(x))
