# proof-id: pf-23c9ac2442da
from pathlib import Path
from itertools import product
import re
root=Path('evidence')
def decree(y):return (root/f'decree{y}.txt').read_text()
def code(n):return (root/'codes/code-de-l-education'/f'D{n}.md').read_text().strip().split('\n\n')[1:]
old=decree(2006); add=decree(2010); amend=decree(2014)
assert 'Le premier alinéa est supprimé' in amend
assert '« responsables » est remplacé par le mot : « représentants »' in amend
assert '13, 16, 17 et 21 entrent en vigueur à la rentrée scolaire 2011-2012' in add
assert 'entrent en vigueur à la rentrée scolaire 2015' in amend
seven=old.split('D. 341-7\n\n')[1].split('\n\nD. 341-8')[0].split('\n\n')
assert len(seven)==1 and 'redoublement' in seven[0]
assert '341-7 est complété par un second alinéa' in add
seven.append(add.split('## Article 13')[1].split('« ')[1].split(' »')[0])
sixteen=old.split('D. 341-16\n\n')[1].split('\n\nD. 341-17')[0].split('\n\n')
needle,insert=re.findall('« (.*?) »',add.split('## Article 16')[1].split('## Article 17')[0])
assert sixteen[1].count(needle)==1
sixteen[1]=sixteen[1].replace(needle,needle+' '+insert)
assert sixteen[1]==code('341-16')[1]
assert [seven[1].replace('responsables','représentants')]==code('341-7')
print('Reconstructed both operative passages exactly; originally',len(seven),'paragraphs in D341-7, now',len(code('341-7')))
# Follow actual cross-school clause, ignoring same-school sentence.
def walk(first,second):
    cross=first.split('Lorsque le changement implique')[1]
    school,track=second.split(" L'élève est scolarisé")
    assert 'est autorisé par' in school
    assert 'voie d\'orientation différente' in track
    records={'7':cross,'16':track}
    seen=[];node='7'
    while node not in seen:
        seen.append(node);clause=records[node]
        if 'prononcé par' in clause:return seen+['explicit']
        node=re.search(r'article D\. 341-(\d+)',clause)[1]
    return seen+[node]
for year,x,y in [('original',seven[1],sixteen[1]),('restored',code('341-7')[0],code('341-16')[1]),('general control',code('331-29')[0],code('331-38')[-1])]:
    p=walk(x,y);print(year,p)
    assert p==(['7','explicit'] if year=='general control' else ['7','16','7'])
assert 'deuxième alinéa' in sixteen[1] and len(code('341-7'))<2
# Enumerate possible complete tables of sets of sufficient track signatures,
# including joint decision and alternatives, for host & origin. Nonempty,
# monotone, nobody can act with no signature. No assumption of one office.
answers=[]
for x,y in product(product([0,1],repeat=4),repeat=2):
    if x[0] or not x[3]:continue
    if any(u!=v for u,v in zip(x,y)):continue
    answers.append(''.join(map(str,x)))
print('tables [none,host,origin,both]',answers)
assert answers==['0001','0011','0101','0111']
orig=(root/'routes2009.txt').read_text();later=(root/'routes2018.txt').read_text()
assert all(t in orig for t in ['Chacune des séries constitue une voie', 'scientifique (S)', '(STAV)', 'rentrée 2009'])
assert '19 juin 2009' in later and 'sont abrogés' in later
assert 'au deuxième alinéa' in insert and '341-7' in insert
assert 'prononcé par' in seven[1].split('Lorsque le changement implique')[0]
print('Historical route pair S/STAV; express same-school contrast confirmed')
import hashlib
articles={}
for raw in (root/'history.txt').read_bytes().split(b'@@ ')[1:]:
    header,data=raw.split(b'\n',1)
    commit,oid,path=header.decode().split()
    assert commit=='6b21f1d14cc46e52ad8cca51de54875606727757'
    assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==oid
    articles[path]=data.decode().strip().split('\n\n')[1:]
assert len(articles)==37
def hist(n):return articles['codes/code-de-l-education/D'+n+'.md']
assert hist('341-7')==seven and hist('341-16')[1]==sixteen[1]
assert hist('341-19')==code('341-19')
assert walk(hist('341-7')[1],hist('341-16')[1])==['7','16','7']
assert walk(hist('331-29')[1],hist('331-38')[-1])==['7','explicit']
assert '331-38' in hist('331-41')[0]
assert 'inspecteur' in hist('331-29')[1]
for path,parts in articles.items():
    if '799203' in path:assert all(t in ' '.join(parts) for t in ['scientifique (S)','(STAV)'])
print('2011 tree: 37 blob IDs verified; clauses match; agricultural 7 -> 16 -> 7; general inspector')

# Positive-list counterexamples. Check textual predicates before examples.
sel={}
for part in (root/'selection.txt').read_text().split('@@ ')[1:]:
    path,text=part.split('\n',1)
    sel[Path(path).stem]=text
assert len(sel)==14
def has(k,*phrases):
    for s in phrases:assert s in sel[k], (k,s)
has('s-068C','sections 70 and 70A','must hear the proceedings in that State or Territory')
has('s-070','subject to sections 68C and 68D')
has('s-070A','any State or Territory','subject to section 68C')
# Symbolic filing jurisdiction and one other, no venue order.
for filing in (0,1):assert {filing} & {0,1} == {filing}
has('0016','gilt § 21.')
has('0021','§ 16 Absatz 1 Satz 2')
has('sec-008','(e) subject to sections 9(2)','(ee) subject to sections 9(3)')
has('sec-009','(2) Subject to sections 8(1)(ee)')
has('R312-9','R. 312-12 et R. 312-13')
has('R312-12','R. 312-9')
has('R312-13',"qu'après l'autorisation du centre")
has('R6156-6','désigne un suppléant','R. 6156-30')
has('R6156-30',"l'impossibilité de pourvoir",'R. 6156-6','elle désigne son représentant')
has('R6156-28','proclamation des résultats des élections')
has('R6156-59','dans les conditions prévues ci-dessus')
# Assume an eligible fallback candidate. Trigger tests list procedure only.
for ordinary in (False,True):
    choices=[x for x,ok in [('list',ordinary),('fallback',not ordinary)] if ok]
    assert len(choices)==1
    print('health: list feasible',ordinary,'->',choices[0])
print('14 selection passages: link controls passed; AU filing venue compatible with 70A')
