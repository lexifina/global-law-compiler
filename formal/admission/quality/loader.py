"""Decimal table loader, tested exact against held classification. No general law inference."""
from combine import *
from pathlib import Path

def encode(data,c):
    check(data,c)
    d=c['precision'];g=c['ticks'];w=max(g).bit_length()
    require(1<data.n<=30 and 0<=d<=10 and 0<w<=40,'unsupported')
    def put(v,b):
        require(type(v)==int and 0<=v<2**b,'out of range');return f'{v:0{b}b}'
    return put(data.n,6)+put(d,4)+put(w,6)+''.join(put(t,w)for t in g)+''.join(put(y,7)for y in data.p)

def load():
    data=held();c,r=json.loads(Path('annexCert.json').read_text())
    return data,c,encode(data,c)

def btable():
    b=Path('AnnexRead.json').read_bytes();require(sha(b)=='6626f36595ca3b0d2ef2b8c7eaadba3d1a4a5d40c5378766d39286f10f375c6c','B')
    take=lambda role:[x['value']for x in json.loads(b)['anchors']if x['role']==role]
    w=take('population units');shares=take('hundredths of one percent')
    require(len(w)==len(shares)+3 and sum(w[:-3])==w[-3],'B counts')
    return ' '.join(map(str,w[-2:]))+'\n'+''.join(f'{p} {q}\n' for p,q in zip(w[:-3],shares))

if __name__=='__main__':
    data,c,wire=load();storage=dict(contract='annexIII/one-vector-bits',members=data.names,
        order='printed order; first row low bit; packed fields big endian, no padding in bit string',
        bits=wire,raw_bits=6+6+6+data.n*max(data.w).bit_length()+2*max(data.c).bit_length(),
        packed_bits=len(wire),table=sha(Path('council.json').read_bytes()),proof=sha(Path('annexCert.json').read_bytes()))
    Path('annex.bin.json.new').write_text(js(storage)+'\n')
    print(wire);print(btable(),end='')
