import hashlib,re,json,pathlib
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
lex=set(json.loads(pathlib.Path(__file__).with_name('lex.json').read_bytes()))
pat=re.compile(r'(?<![\w-])((?:'+ '|'.join(sorted(lex))+r')(?: [a-záéíóúñü]{1,24}){1,4}) \1(?![\w-])',re.I)
def broad(t,l):
 if l!='es':return []
 return [(m.start(),m.end(),100 if m[1].count(' ')>=2 else 85 if len(m[1])>=8 else 65) for m in pat.finditer(t) if len(set(m[1].lower().split()))>1 and not m[0].isupper() and t[max(0,m.start()-35):m.start()].strip() and t[m.end():m.end()+35].strip()]
strong=set('de la|de las|de los|en el|en la|en las|en los|con el|con la|a la|a los|por el|por la|para la|para el|a las|de su|que se|de un|de una|por los|de este|de esta|con los|a partir de|en caso de|de acuerdo con|de conformidad con|en relación con|por parte de|en virtud de|en materia de|en su caso|en el plazo de|de fecha'.split('|'))
def score(z):
 w=z[:len(z)//2];return (100 if w.count(' ')>=2 else 90 if len(w)>=6 else 80) if w in strong and z==w+' '+w else 0
def matches(t,l):return [(a,b,score(t[a:b])) for a,b,n in broad(t,l) if score(t[a:b])]
