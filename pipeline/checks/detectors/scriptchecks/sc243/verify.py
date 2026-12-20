from readlead.verify import verify
import json
x,=json.load(open('../scriptchecks/sc243/proof.json'));x.update(k='num',words=x['w'],z=[36,75,98],rule='dms',a=x['i'],b=x['j'])
verify([x]);assert x['verified'] and x['match']=='exact' and len(x['clip'])<=720;print(x['match'],len(x['clip']),x['status'])
