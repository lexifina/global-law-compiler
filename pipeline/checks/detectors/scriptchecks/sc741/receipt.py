from common import *
import newdet
P=Path('../scriptchecks/sc741').resolve();proof=json.load(open(P/'proof.json'));key=proof['key'];det='scs-qldxref';match=[r for r in newdet.incoming()[1] if r['detector']==det];assert [x['key'] for x in match]==[key];print('incoming',key)
with open('../boost/scs-sc741-rank.json','x') as f:json.dump(dict(keys=[key],cell='sc741',detector=det,version='20261219.1',release='ba02b5ca4ede5781e93b8a9925d805cb647f0fddd76a6582d5c1805552dcc9ab',mode='pilot only',operator_note='HOLD for authorized paired Dead references reading only. scriptchecks/sc741/proof.json; seed 741190250, 7/8 withdrawn. No redraw or recoding.',coordinates=str(P/'coordinates-v2.json')),f)
