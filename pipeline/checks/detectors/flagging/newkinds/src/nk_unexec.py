# nk-unexec: an amending instruction that cannot be carried out on the text in force (its target words or unit
# are absent, already repealed, or already in force), as the official consolidator records it.
# Rule UX-DE: gesetze-im-internet "Stand"/"Sonst" notes "... ist nicht ausführbar" (federal law, held in verzeichnis.json).
# The error lies in the amending act as published in the Federal Law Gazette; the consolidated act is the place shown.
import json, re, hashlib, os, collections, sys
W='/data/lint/work/flagging/newkinds'; os.makedirs(W+'/unexec',exist_ok=True)
def key(*a): return 'nk-ux:'+hashlib.sha1('|'.join(map(str,a)).encode()).hexdigest()[:24]
UX=re.compile(r"nicht\s+ausführbar|nicht\s+ausgeführt\s+werden|konnte\s+nicht\s+ausgeführt|nicht\s+durchführbar")
AMD=re.compile(r"(?:Art\.\s*\d+[a-z]?\s*(?:Abs\.\s*\d+\s*)?(?:Nr\.\s*\d+[a-z]?\s*)?(?:Buchst\.\s*[a-z]+\s*)?(?:§\s*\d+[a-z]?\s*)?)?(?:G|V|VO|Bek|Gesetz)\s+v\.\s*\d{1,2}\.\d{1,2}\.\d{4}\s+I\s+(?:Nr\.\s*)?\d+")
CAUSE=[('no official table of contents',r"keine\s+amtliche\s+Inhaltsübersicht"),('target absent',r"nicht\s+vorhanden|nicht\s+enthalten|existiert\s+nicht|fehlt"),
       ('target already repealed',r"Aufhebung|aufgehoben|gegenstandslos"),
       ('amended law already in force',r"bereits\s+(?:zum\s+[\d.]+\s+)?in\s+Kraft\s+getreten|zum\s+Zeitpunkt\s+des\s+Inkrafttretens"),
       ('instruction too vague',r"Bestimmtheit|unklar|nicht\s+eindeutig"),
       ('wording not found',r"Wort|Wörter|Angabe|Satz|Text")]
def cause(t):
    for n,p in CAUSE:
        if re.search(p,t): return n
    return 'not stated'
def judge(typ, txt):
    '''None if the note records no unexecutable instruction, else (amending act, cause).'''
    if typ=='Hinweis' and 'noch nicht' in txt: return None
    if not UX.search(txt): return None
    if not re.search(r'Änderung|Art\.\s*\d',txt): return None   # a note about an amending instruction, not ordinary text
    m=AMD.search(txt); return (m.group(0) if m else None, cause(txt))
def run():
    out=[]; tests=[]
    d=json.load(open('/data/lint/corpora/germany-law/verzeichnis.json'))
    for a in d:
        for st in a.get('stand') or []:
            if not (isinstance(st,list) and len(st)>1): continue
            typ,txt=st[0],st[1]
            j=judge(typ,txt)
            if not j: continue
            amender,c=j
            out.append(dict(key=key('de',a['slug'],txt),cc='de',level='acts',lang='de',act='bund/gesetze/'+a['slug'],prov='bund/gesetze/'+a['slug']+'#stand',
                kind='Amendment that cannot be carried out',words=txt[:300],url=f"https://www.gesetze-im-internet.de/{a['slug']}/",status='flag',detector='nk-unexec',
                version='0.1',rule='UX-DE',amending=amender,group=(amender or '')+'|'+c,cause=c,act_abbr=a.get('jurabk'),
                why=f"The official consolidated text of the {a.get('jurabk')} notes that an amending instruction ({amender or 'see note'}) cannot be carried out ({c}). Is the amending act's instruction defective as published?"))
    with open(W+'/unexec/flags.jsonl','w') as f:
        for r in out: f.write(json.dumps(r,ensure_ascii=False)+'\n')
    print('flags',len(out),collections.Counter(r['cause'] for r in out),'no amender',sum(1 for r in out if not r['amending']))
if __name__=='__main__': run()
