import json,sys,gzip,collections,re,hashlib
sha=lambda x:hashlib.sha256(x.encode()).hexdigest()
base="""Verordnung Verordnungen Gesetzes Bestimmungen Bestimmung Artikel Artikeln Abschnitt Abschnitte Absatz Absätze Absätzen Bundesgesetz Bundesrates Bundesrat Bundesversammlung Bundesamt Behörden Behörde Kantone Kantonen Kanton Gemeinde Gemeinden Gemeinderat Regierungsrat Regierungsrates Kantonsrat Verwaltung Verwaltungsrat Verfügung Verfügungen Verfahren Beschwerde Beschwerden Entscheid Entscheide Entscheidung Entscheidungen Bewilligung Bewilligungen Voraussetzung Voraussetzungen Massnahmen Maßnahmen Vorschriften Vorschrift Geltungsbereich Inkrafttreten Änderung Änderungen Anwendung Ausnahmen Ausnahme Ausführung Durchführung Vollzug Departement Unterstützung Schutz Sicherheit Gesundheit Personen Person Öffentlichkeit Öffentlichkeit Organisation Organisationen Einrichtungen Einrichtung Aufgaben Tätigkeiten Tätigkeit Ausbildung Weiterbildung Genehmigung Gesuch Gesuche Unterlagen Verzeichnis Betriebe Unternehmen Kontrolle Kontrollen Verwaltung Kommission Kommissionen Mitglieder Mitgliedern Informationen Einrichtungen Verantwortung Zuständigkeit Zuständigkeiten Vorschlag Antrag Anforderungen Vereinbarung Vereinbarungen Verpflichtungen Verpflichtung Leistungen Vorschriften Regelung Regelungen Grundlage Grundlagen Verhältnis Verhältnis Rechte Pflichten Mitteilung Behandlung Erteilung Verwendung Bezeichnung Aufsicht Einsicht Veröffentlichung Aufhebung Erfüllung Verhältnis Zusammenhang Bestätigung Eigentümer Grundstück Grundstücke Schutzmassnahmen Nachweis Beurteilung Voraussetzungen Prüfung Prüfungen Rechtsmittel Versicherung Versicherungen Bevölkerung Präsident Präsidentin Präsidenten Direktion Sitzung Sitzungen Entschädigung Verhältnisse Verkehr Strassen Strasse Anlagen Auskunft Auskünfte Bewilligungsbehörde Berechtigung Beschluss Beschlüsse Begründung Ausschreibung Rechtskraft Entwicklung Bestandes öffentlichen öffentliche öffentlich zuständige zuständigen zuständig erforderlichen erforderlich insbesondere grundsätzlich entsprechend entsprechenden betreffenden zwischen vorgesehenen vorgesehen folgenden betreffend innerhalb ausserhalb außerhalb mindestens höchstens spätestens gleichzeitig zusammen schriftlich schriftliche zustimmen unterbreitet unterstehen unterliegt unterliegen Bestimmungen anwendbar vorbehalten veröffentlicht festgelegt geregelt spätestens berechtigt verpflichtet geeignete geeigneten notwendigen durchzuführen sicherzustellen massgebend maßgebend geändert aufgehoben beschlossen erlassen entschieden Beachtung Einhaltung einzureichen einzuhalten unmittelbar ausdrücklich entsprechende notwendigen berücksichtigt sonstigen allgemeinen eigenen einzelnen besonderen weiteren gesetzlichen zuständiger beziehungsweise nachstehenden zugelassen erteilt durchzuführenden bezeichnet anerkannt anerkannte anerkannten sinngemäss sinngemäß Bestimmungen angewendet einzuholen""".split()
base+="Bedingungen Berufsausübung Berufsbildung Berufsmaturität Betreuung Bevölkerungsschutz Bundesstrafgerichts Dienstjahre Dienststellenleiter Eidgenossenschaft Eidgenössischen Eingliederung Einreichung Gerichtspräsidenten Grundsatz Grundsätze Handelshemmnisse Handelsregister Inkrafttretens Jugendstrafprozessordnung Kantonstierarzt Notariatskommission Rahmenvereinbarung Spruchkörper Staatsanwaltschaft Stimmengleichheit Vertragsparteien Wasserkraft Zivilprozessordnung Zulassungsvoraussetzungen arbeitnehmenden kantonalen ordnungsgemäss regelmässige stimmberechtigte".split()
var=collections.defaultdict(set)
for w in set(base):
 for i in range(1,len(w)-2):
  p,c,s=w[:i],w[i],w[i+1:]
  for v in (p+s,p+c+c+s,p+s[0]+c+s[1:]):
   if v not in base:var[v].add(w)
lex={k:next(iter(v)) for k,v in var.items() if len(k)>=8 and len(v)==1}
pairs="nach:Artikel nach:Absatz nach:Massgabe nach:den für:die für:den durch:die durch:den durch:das über:die über:den wird:die sind:die werden:die oder:die und:die mit:der auf:die sowie:die von:der von:den gemäss:Artikel gemäss:Absatz".split()
lex.update({x.replace(':',''):x.replace(':',' ') for x in pairs if len(x)>=7})
for k in 'beschossen Einreihung entscheiden Leitungen Betätigung Gemeindeart Begrünung unterlegen einzureihen'.split():lex.pop(k,None)
def matches(t,l):
 if l!='de':return
 for m in re.finditer(r'\b[A-Za-zÄÖÜäöüß]{6,}\b',t):
  a,b=m.span();z=m[0]
  if z not in lex or t.count(z)!=1 or min(a,len(t)-b)<8:continue
  if re.search(r'[|\t\f│¦‖#]|\S {3,}\S|\bsic\b',t[max(0,a-65):b+65]):continue
  yield a,b,3 if ' '+lex[z]+' ' in t else 2 if len(z)>10 else 1
if __name__=='__main__':
 hits=[];nums=collections.Counter();good=collections.Counter()
 for line in (r for p in sys.argv[1:] for r in gzip.open(p)):
  part,u,h,act,i,t=json.loads(line);nums[u]+=1
  for a,b,n in matches(t,'de'):hits.append([part,u,h,act,i,sha(t),a,b,n,t[a:b]])
 print(nums,len(hits),collections.Counter(x[1] for x in hits));print(collections.Counter(x[-1] for x in hits).most_common(90));json.dump(hits,open('hits.json','w'))
