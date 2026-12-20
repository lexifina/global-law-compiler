"""Producer reading A only. Byte offsets in provision UTF-8. Never approves."""
import json,hashlib,pathlib,sys
sha=lambda b:hashlib.sha256(b).hexdigest()
D='e435856cb2fa33cd114af30a003b13dff8dea0ae5508ee51b8177d98108fb3f7'
def check(b,why):
 if not b:raise ValueError(why)

def load():
 raw=pathlib.Path('AR-input').read_bytes();check(sha(raw)==D,'source');a=json.loads(raw)
 for z in a['anchors']:
  key=str(z['ordinal']);u=a['raw'][key];s=u['source'];check(z['text']==s['sha256']==sha(u['text'].encode()),'text')
  check(z['packet']==sha(json.dumps(u,ensure_ascii=False,separators=(',',':')).encode()),'packet');check(z['host']=='servicios.infoleg.gob.ar' and s['act']=='ley-20972' and u['version']=='strong/1','identity')
 return [a['raw'][str(i)]for i in (45171,45172)]

def sites(a,b):
 # freeze all clauses, including omitted branches, on the original input.
 for i,(u,fields) in enumerate([(a,[('condition','La designación, en tal caso,'),('event','dentro de las 48 horas siguientes al hecho de la acefalía.'),('population','La asamblea se constituirá en primera convocatoria con la presencia de las dos terceras partes de los miembros de cada Cámara que la componen.'),('exception','Si no se logra ese quórum, se reunirá nuevamente a las 48 horas siguientes, constituyéndose en tal caso con simple mayoría de los miembros de cada Cámara.')]),(b,[('effect','La designación se hará por mayoría absoluta de los presentes.'),('condition','Si no se obtuviere esa mayoría en la primera votación'),('priority','se hará por segunda vez,'),('population','limitándose a las dos personas que en la primera hubiesen obtenido mayor número de sufragios.'),('exception','En caso de empate, se repetirá la votación, y si resultase nuevo empate, decidirá el presidente de la asamblea votando por segunda vez.'),('mode_text','El voto será siempre nominal.'),('scope','La designación deberá quedar concluida en una sola reunión de la asamblea.')])]):
  t=u['text'];end=0
  for role,span in fields:
   check(t.count(span)==1 and t.index(span)>=end,role);j=t.index(span);end=j+len(span)
   yield i,('what' if role=='mode_text' else role),span,j,end
  check('Ley Nº 25.716 B.O. 08/01/2003' in t,'edition')

def bind():
 sys.path.insert(0,'../strong-core');import strong
 packet=load()
 for i,role,span,l,r in sites(*packet):
  u=packet[i];x=u['text'].encode();beg=len(u['text'][:l].encode());fin=beg+len(span.encode());check(x[beg:fin].decode()==span,'span')
  strong.add(u,role,span,l,r,bytes=[beg,fin],sha256=sha(x[beg:fin]),path='A')
 for u in packet:check(strong.validate(u),'strong')
 return packet
if __name__=='__main__':
 p=bind();print(sum(len(u['fields']) for u in p));pathlib.Path('ar-fields.new').write_text(json.dumps(p,ensure_ascii=False,indent=2))
