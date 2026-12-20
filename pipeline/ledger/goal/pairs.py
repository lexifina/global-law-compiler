#!/usr/bin/env python3
"""Synthetic heldout pairs for checks nb-07 and nb-08.

All statutes are invented. No real act, authority, place or person is named.
rows() yields dicts: type, lang, id, bad, good, feature.
A flagged 'bad' text is a lead to inspect, not a legal conclusion.
Python standard library only.  Usage: python3 pairs.py > pairs.jsonl
"""
import json
import random
import sys
import datetime as _dt

PER_TYPE_LANG = 60          # faulty/clean twin pairs per type and language
LANGS = ["en", "de", "fr", "it", "es", "nl", "pl", "pt"]
SEED = 20261127

MONTHS = {
    "en": "January February March April May June July August September October November December",
    "de": "Januar Februar März April Mai Juni Juli August September Oktober November Dezember",
    "fr": "janvier février mars avril mai juin juillet août septembre octobre novembre décembre",
    "it": "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre",
    "es": "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre",
    "nl": "januari februari maart april mei juni juli augustus september oktober november december",
    "pl": "stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia",
    "pt": "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro",
}


def fdate(lang, d):
    m = MONTHS[lang].split()[d.month - 1]
    day = d.day
    if lang == "en":
        return "%d %s %d" % (day, m, d.year)
    if lang == "de":
        return "%d. %s %d" % (day, m, d.year)
    if lang == "fr":
        return "%s %s %d" % ("1er" if day == 1 else str(day), m, d.year)
    if lang == "it":
        return "%s %s %d" % ("1°" if day == 1 else str(day), m, d.year)
    if lang in ("es", "pt"):
        return "%d de %s de %d" % (day, m, d.year)
    if lang == "nl":
        return "%d %s %d" % (day, m, d.year)
    if lang == "pl":
        return "%d %s %d r." % (day, m, d.year)
    raise KeyError(lang)


def add_months(d, n):
    y, m = d.year, d.month - 1 + n
    return _dt.date(y + m // 12, m % 12 + 1, 1)


LANG = {}

LANG["en"] = {
 "art": "Article",
 "purpose": "This Act governs {topic}.",
 "def": "For the purposes of this Act, \"{term}\" means {defn}.",
 "within": " within the meaning of Article {d}",
 "deleg": "The competent ministry shall lay down by regulation {m}.",
 "eif_all": "This Act enters into force on {D1}.",
 "eif_exc": "This Act enters into force on {D1}, with the exception of Article {x}, which enters into force on {D2}.",
 "eif_exc2": "This Act enters into force on {D1}, with the exception of Articles {x} and {y}, which enter into force on {D2}.",
 "derog": "By way of derogation from Article {e}, Article {x} enters into force on {D2}.",
 "from": "Article {x} applies from {D2}.",
 "trans": "Until {D2}, for the purposes of Article {o}, \"{term}\" means {defn}.",
 "rep": "Article {k} is repealed.",
 "rep_from": "Article {k} is repealed with effect from {D}.",
 "rep_none": "Article {k} is repealed without replacement.",
 "rep_two": "Articles {k} and {j} are repealed.",
 "rep_body": "(Repealed)",
 "rep_repl": "Article {k} is replaced by the following: \"{txt}\"",
 "save": "Regulations adopted under Article {k} before its repeal remain in force until they are replaced.",
 "cease": "Article {o} ceases to have effect on {D}.",
 "dom": [
  {"topic": "the use of moorings in public harbours", "term": "long-stay berth",
   "defn": "a mooring allocated to the same vessel for more than ninety consecutive days",
   "op": "The harbour office shall keep a register of every long-stay berth{r}.",
   "matter": "the form of the mooring register",
   "op2": "The register shall be kept in the form laid down in the regulation adopted under Article {k}.",
   "proc": "Where a berth is left vacant for thirty days, the harbour office may reallocate it after giving fourteen days' notice.",
   "op3": "Before reallocating a berth, the harbour office shall follow the procedure in Article {k}.",
   "f1": "The harbour office shall publish its opening hours at each harbour entrance.",
   "f2": "Each harbour shall display a plan of its moorings."},
  {"topic": "the testing of public drinking fountains", "term": "monitored fountain",
   "defn": "a public fountain connected to the drinking water network",
   "op": "The water authority shall take samples from each monitored fountain{r} at least four times a year.",
   "matter": "the methods of sampling and analysis",
   "op2": "Samples shall be analysed by the methods laid down in the regulation adopted under Article {k}.",
   "proc": "Where a sample exceeds a limit value, the fountain shall be closed until a second sample complies.",
   "op3": "Article {k} applies to every fountain from which samples are taken under this Act.",
   "f1": "The water authority shall publish the results of the samples each quarter.",
   "f2": "Each fountain shall bear a sign stating whether its water is drinkable."},
  {"topic": "the maintenance of public street lighting", "term": "historic lamp",
   "defn": "a street lamp whose mast was installed before 1950",
   "op": "The municipal works department shall inspect every historic lamp{r} once every two years.",
   "matter": "the content of the inspection report",
   "op2": "Each inspection shall be recorded in a report drawn up in accordance with the regulation adopted under Article {k}.",
   "proc": "A lamp found to be unstable shall be switched off and secured within forty-eight hours.",
   "op3": "Where an inspection reveals a defect, Article {k} applies.",
   "f1": "Lamps shall be switched on no later than thirty minutes after sunset.",
   "f2": "The works department shall keep a map of all lighting points."},
  {"topic": "the supervision of bridges on local roads", "term": "minor bridge",
   "defn": "a bridge with a span of less than twelve metres",
   "op": "The road authority shall determine the load rating of each minor bridge{r}.",
   "matter": "the method for determining load ratings",
   "op2": "The load rating shall be determined by the method laid down in the regulation adopted under Article {k}.",
   "proc": "Where the load rating of a bridge has not been determined, a provisional limit of three tonnes applies.",
   "op3": "Pending the determination of its load rating, Article {k} applies to the bridge.",
   "f1": "Each bridge shall carry a plate showing its identification number.",
   "f2": "The road authority shall clear the drainage openings of bridges every spring."},
  {"topic": "the safety of equipment in public playgrounds", "term": "fixed play structure",
   "defn": "any play equipment anchored to the ground in a public playground",
   "op": "The park administration shall have every fixed play structure{r} examined once a year.",
   "matter": "the qualifications required of examiners",
   "op2": "Examinations shall be carried out by examiners holding the qualifications laid down in the regulation adopted under Article {k}.",
   "proc": "Equipment found to be unsafe shall be fenced off on the day of the examination.",
   "op3": "Article {k} applies to any equipment found to be unsafe during an examination.",
   "f1": "Playgrounds shall be open from sunrise to sunset.",
   "f2": "Each playground shall display the telephone number of the park administration."},
 ],
}

LANG["de"] = {
 "art": "Art.",
 "purpose": "Dieses Gesetz regelt {topic}.",
 "def": "Im Sinne dieses Gesetzes ist „{term}“ {defn}.",
 "within": " im Sinne von Artikel {d}",
 "deleg": "Das zuständige Ministerium regelt durch Verordnung {m}.",
 "eif_all": "Dieses Gesetz tritt am {D1} in Kraft.",
 "eif_exc": "Dieses Gesetz tritt am {D1} in Kraft, mit Ausnahme von Artikel {x}, der am {D2} in Kraft tritt.",
 "eif_exc2": "Dieses Gesetz tritt am {D1} in Kraft, mit Ausnahme der Artikel {x} und {y}, die am {D2} in Kraft treten.",
 "derog": "Abweichend von Artikel {e} tritt Artikel {x} am {D2} in Kraft.",
 "from": "Artikel {x} gilt ab dem {D2}.",
 "trans": "Bis zum {D2} gilt für die Anwendung von Artikel {o} als „{term}“ {defn}.",
 "rep": "Artikel {k} wird aufgehoben.",
 "rep_from": "Artikel {k} wird mit Wirkung vom {D} aufgehoben.",
 "rep_none": "Artikel {k} wird ersatzlos aufgehoben.",
 "rep_two": "Die Artikel {k} und {j} werden aufgehoben.",
 "rep_body": "(aufgehoben)",
 "rep_repl": "Artikel {k} erhält folgende Fassung: „{txt}“",
 "save": "Die vor der Aufhebung von Artikel {k} gestützt auf diesen erlassenen Verordnungen bleiben bis zu ihrer Ersetzung in Kraft.",
 "cease": "Artikel {o} tritt am {D} außer Kraft.",
 "dom": [
  {"topic": "die Nutzung von Liegeplätzen in öffentlichen Häfen", "term": "Dauerliegeplatz",
   "defn": "ein Liegeplatz, der demselben Wasserfahrzeug für mehr als neunzig aufeinanderfolgende Tage zugewiesen ist",
   "op": "Das Hafenamt führt ein Verzeichnis aller Dauerliegeplätze{r}.",
   "matter": "die Form des Liegeplatzverzeichnisses",
   "op2": "Das Verzeichnis wird in der Form geführt, die die gestützt auf Artikel {k} erlassene Verordnung bestimmt.",
   "proc": "Bleibt ein Liegeplatz dreißig Tage unbenutzt, so kann das Hafenamt ihn nach einer Ankündigungsfrist von vierzehn Tagen neu zuweisen.",
   "op3": "Vor der Neuzuweisung eines Liegeplatzes ist das Verfahren nach Artikel {k} einzuhalten.",
   "f1": "Das Hafenamt veröffentlicht seine Öffnungszeiten an jeder Hafeneinfahrt.",
   "f2": "In jedem Hafen ist ein Plan der Liegeplätze auszuhängen."},
  {"topic": "die Überwachung öffentlicher Trinkbrunnen", "term": "überwachter Brunnen",
   "defn": "ein öffentlicher Brunnen, der an das Trinkwassernetz angeschlossen ist",
   "op": "Die Wasserbehörde entnimmt jedem überwachten Brunnen{r} mindestens viermal jährlich Proben.",
   "matter": "die Verfahren der Probenahme und der Analyse",
   "op2": "Die Proben werden nach den Verfahren analysiert, die die gestützt auf Artikel {k} erlassene Verordnung festlegt.",
   "proc": "Überschreitet eine Probe einen Grenzwert, so wird der Brunnen geschlossen, bis eine zweite Probe den Anforderungen entspricht.",
   "op3": "Artikel {k} gilt für jeden Brunnen, dem nach diesem Gesetz Proben entnommen werden.",
   "f1": "Die Wasserbehörde veröffentlicht die Ergebnisse der Proben vierteljährlich.",
   "f2": "Jeder Brunnen trägt ein Schild, das angibt, ob sein Wasser trinkbar ist."},
  {"topic": "den Unterhalt der öffentlichen Straßenbeleuchtung", "term": "historische Leuchte",
   "defn": "eine Straßenleuchte, deren Mast vor 1950 errichtet wurde",
   "op": "Das Bauamt der Gemeinde prüft jede historische Leuchte{r} alle zwei Jahre.",
   "matter": "den Inhalt des Prüfberichts",
   "op2": "Über jede Prüfung wird ein Bericht nach der gestützt auf Artikel {k} erlassenen Verordnung erstellt.",
   "proc": "Eine Leuchte, die sich als nicht standsicher erweist, ist innerhalb von achtundvierzig Stunden abzuschalten und zu sichern.",
   "op3": "Ergibt eine Prüfung einen Mangel, so findet Artikel {k} Anwendung.",
   "f1": "Die Leuchten sind spätestens dreißig Minuten nach Sonnenuntergang einzuschalten.",
   "f2": "Das Bauamt führt einen Plan aller Lichtpunkte."},
  {"topic": "die Aufsicht über Brücken an Gemeindestraßen", "term": "Kleinbrücke",
   "defn": "eine Brücke mit einer Spannweite von weniger als zwölf Metern",
   "op": "Die Straßenbehörde bestimmt die Tragfähigkeit jeder Kleinbrücke{r}.",
   "matter": "das Verfahren zur Bestimmung der Tragfähigkeit",
   "op2": "Die Tragfähigkeit wird nach dem Verfahren bestimmt, das die gestützt auf Artikel {k} erlassene Verordnung festlegt.",
   "proc": "Ist die Tragfähigkeit einer Brücke nicht bestimmt, so gilt eine vorläufige Gewichtsbeschränkung von drei Tonnen.",
   "op3": "Bis zur Bestimmung ihrer Tragfähigkeit gilt für die Brücke Artikel {k}.",
   "f1": "Jede Brücke trägt ein Schild mit ihrer Kennnummer.",
   "f2": "Die Straßenbehörde reinigt die Entwässerungsöffnungen der Brücken jedes Frühjahr."},
  {"topic": "die Sicherheit der Geräte auf öffentlichen Spielplätzen", "term": "ortsfestes Spielgerät",
   "defn": "jedes auf einem öffentlichen Spielplatz im Boden verankerte Spielgerät",
   "op": "Die Parkverwaltung lässt jedes ortsfeste Spielgerät{r} einmal jährlich prüfen.",
   "matter": "die Anforderungen an die Befähigung der Prüfer",
   "op2": "Die Prüfungen werden von Prüfern durchgeführt, welche die Befähigung nach der gestützt auf Artikel {k} erlassenen Verordnung besitzen.",
   "proc": "Ein als unsicher befundenes Gerät ist am Tag der Prüfung abzusperren.",
   "op3": "Auf jedes bei einer Prüfung als unsicher befundene Gerät findet Artikel {k} Anwendung.",
   "f1": "Spielplätze sind von Sonnenaufgang bis Sonnenuntergang geöffnet.",
   "f2": "Auf jedem Spielplatz ist die Telefonnummer der Parkverwaltung anzugeben."},
 ],
}

LANG["fr"] = {
 "art": "Article",
 "purpose": "La présente loi régit {topic}.",
 "def": "Au sens de la présente loi, on entend par « {term} » {defn}.",
 "within": " au sens de l'article {d}",
 "deleg": "Le ministère compétent fixe par règlement {m}.",
 "eif_all": "La présente loi entre en vigueur le {D1}.",
 "eif_exc": "La présente loi entre en vigueur le {D1}, à l'exception de l'article {x}, qui entre en vigueur le {D2}.",
 "eif_exc2": "La présente loi entre en vigueur le {D1}, à l'exception des articles {x} et {y}, qui entrent en vigueur le {D2}.",
 "derog": "Par dérogation à l'article {e}, l'article {x} entre en vigueur le {D2}.",
 "from": "L'article {x} s'applique à compter du {D2}.",
 "trans": "Jusqu'au {D2}, pour l'application de l'article {o}, on entend par « {term} » {defn}.",
 "rep": "L'article {k} est abrogé.",
 "rep_from": "L'article {k} est abrogé à compter du {D}.",
 "rep_none": "L'article {k} est abrogé sans remplacement.",
 "rep_two": "Les articles {k} et {j} sont abrogés.",
 "rep_body": "(Abrogé)",
 "rep_repl": "L'article {k} est remplacé par la disposition suivante : « {txt} »",
 "save": "Les règlements pris en application de l'article {k} avant son abrogation demeurent en vigueur jusqu'à leur remplacement.",
 "cease": "L'article {o} cesse de produire ses effets le {D}.",
 "dom": [
  {"topic": "l'utilisation des postes d'amarrage dans les ports publics", "term": "poste de longue durée",
   "defn": "un poste d'amarrage attribué au même bateau pendant plus de quatre-vingt-dix jours consécutifs",
   "op": "La capitainerie tient un registre de chaque poste de longue durée{r}.",
   "matter": "la forme du registre des postes d'amarrage",
   "op2": "Le registre est tenu dans la forme fixée par le règlement pris en application de l'article {k}.",
   "proc": "Lorsqu'un poste reste inoccupé pendant trente jours, la capitainerie peut le réattribuer après un préavis de quatorze jours.",
   "op3": "Avant de réattribuer un poste, la capitainerie suit la procédure prévue à l'article {k}.",
   "f1": "La capitainerie affiche ses heures d'ouverture à chaque entrée du port.",
   "f2": "Chaque port affiche un plan de ses postes d'amarrage."},
  {"topic": "le contrôle des fontaines publiques d'eau potable", "term": "fontaine contrôlée",
   "defn": "une fontaine publique raccordée au réseau d'eau potable",
   "op": "L'autorité de l'eau prélève des échantillons sur chaque fontaine contrôlée{r} au moins quatre fois par an.",
   "matter": "les méthodes de prélèvement et d'analyse",
   "op2": "Les échantillons sont analysés selon les méthodes fixées par le règlement pris en application de l'article {k}.",
   "proc": "Lorsqu'un échantillon dépasse une valeur limite, la fontaine est fermée jusqu'à ce qu'un second échantillon soit conforme.",
   "op3": "L'article {k} s'applique à toute fontaine faisant l'objet de prélèvements en vertu de la présente loi.",
   "f1": "L'autorité de l'eau publie chaque trimestre les résultats des prélèvements.",
   "f2": "Chaque fontaine porte un panneau indiquant si son eau est potable."},
  {"topic": "l'entretien de l'éclairage public", "term": "lampadaire historique",
   "defn": "un lampadaire dont le mât a été installé avant 1950",
   "op": "Le service des travaux de la commune inspecte chaque lampadaire historique{r} tous les deux ans.",
   "matter": "le contenu du rapport d'inspection",
   "op2": "Chaque inspection fait l'objet d'un rapport établi conformément au règlement pris en application de l'article {k}.",
   "proc": "Un lampadaire jugé instable est éteint et sécurisé dans un délai de quarante-huit heures.",
   "op3": "Lorsqu'une inspection révèle un défaut, l'article {k} est applicable.",
   "f1": "Les lampadaires sont allumés au plus tard trente minutes après le coucher du soleil.",
   "f2": "Le service des travaux tient un plan de tous les points lumineux."},
  {"topic": "la surveillance des ponts des routes communales", "term": "petit ouvrage",
   "defn": "un pont dont la portée est inférieure à douze mètres",
   "op": "L'autorité routière détermine la capacité portante de chaque petit ouvrage{r}.",
   "matter": "la méthode de détermination de la capacité portante",
   "op2": "La capacité portante est déterminée selon la méthode fixée par le règlement pris en application de l'article {k}.",
   "proc": "Tant que la capacité portante d'un pont n'est pas déterminée, une limite provisoire de trois tonnes s'applique.",
   "op3": "Dans l'attente de la détermination de sa capacité portante, l'article {k} s'applique au pont.",
   "f1": "Chaque pont porte une plaque indiquant son numéro d'identification.",
   "f2": "L'autorité routière dégage chaque printemps les orifices d'évacuation des ponts."},
  {"topic": "la sécurité des équipements des aires de jeux publiques", "term": "structure de jeu fixe",
   "defn": "tout équipement de jeu ancré au sol dans une aire de jeux publique",
   "op": "L'administration des parcs fait examiner chaque structure de jeu fixe{r} une fois par an.",
   "matter": "les qualifications exigées des contrôleurs",
   "op2": "Les examens sont effectués par des contrôleurs possédant les qualifications fixées par le règlement pris en application de l'article {k}.",
   "proc": "Un équipement jugé dangereux est isolé le jour même de l'examen.",
   "op3": "L'article {k} s'applique à tout équipement jugé dangereux lors d'un examen.",
   "f1": "Les aires de jeux sont ouvertes du lever au coucher du soleil.",
   "f2": "Chaque aire de jeux affiche le numéro de téléphone de l'administration des parcs."},
 ],
}

LANG["it"] = {
 "art": "Articolo",
 "purpose": "La presente legge disciplina {topic}.",
 "def": "Ai fini della presente legge, per «{term}» si intende {defn}.",
 "within": " ai sensi dell'articolo {d}",
 "deleg": "Il ministero competente stabilisce con regolamento {m}.",
 "eif_all": "La presente legge entra in vigore il {D1}.",
 "eif_exc": "La presente legge entra in vigore il {D1}, ad eccezione dell'articolo {x}, che entra in vigore il {D2}.",
 "eif_exc2": "La presente legge entra in vigore il {D1}, ad eccezione degli articoli {x} e {y}, che entrano in vigore il {D2}.",
 "derog": "In deroga all'articolo {e}, l'articolo {x} entra in vigore il {D2}.",
 "from": "L'articolo {x} si applica a decorrere dal {D2}.",
 "trans": "Fino al {D2}, ai fini dell'articolo {o}, per «{term}» si intende {defn}.",
 "rep": "L'articolo {k} è abrogato.",
 "rep_from": "L'articolo {k} è abrogato a decorrere dal {D}.",
 "rep_none": "L'articolo {k} è abrogato senza sostituzione.",
 "rep_two": "Gli articoli {k} e {j} sono abrogati.",
 "rep_body": "(Abrogato)",
 "rep_repl": "L'articolo {k} è sostituito dal seguente: «{txt}»",
 "save": "I regolamenti adottati ai sensi dell'articolo {k} prima della sua abrogazione restano in vigore fino alla loro sostituzione.",
 "cease": "L'articolo {o} cessa di avere efficacia il {D}.",
 "dom": [
  {"topic": "l'uso degli ormeggi nei porti pubblici", "term": "ormeggio di lunga durata",
   "defn": "un ormeggio assegnato alla stessa imbarcazione per più di novanta giorni consecutivi",
   "op": "L'ufficio del porto tiene un registro di ogni ormeggio di lunga durata{r}.",
   "matter": "la forma del registro degli ormeggi",
   "op2": "Il registro è tenuto nella forma stabilita dal regolamento adottato ai sensi dell'articolo {k}.",
   "proc": "Se un ormeggio resta libero per trenta giorni, l'ufficio del porto può riassegnarlo con un preavviso di quattordici giorni.",
   "op3": "Prima di riassegnare un ormeggio, l'ufficio del porto segue la procedura di cui all'articolo {k}.",
   "f1": "L'ufficio del porto espone il proprio orario di apertura a ogni ingresso del porto.",
   "f2": "Ogni porto espone una pianta dei propri ormeggi."},
  {"topic": "il controllo delle fontanelle pubbliche di acqua potabile", "term": "fontanella controllata",
   "defn": "una fontanella pubblica collegata alla rete dell'acqua potabile",
   "op": "L'autorità idrica preleva campioni da ogni fontanella controllata{r} almeno quattro volte l'anno.",
   "matter": "i metodi di prelievo e di analisi",
   "op2": "I campioni sono analizzati secondo i metodi stabiliti dal regolamento adottato ai sensi dell'articolo {k}.",
   "proc": "Se un campione supera un valore limite, la fontanella è chiusa finché un secondo campione non risulti conforme.",
   "op3": "L'articolo {k} si applica a ogni fontanella sottoposta a prelievo ai sensi della presente legge.",
   "f1": "L'autorità idrica pubblica ogni trimestre i risultati dei prelievi.",
   "f2": "Ogni fontanella reca un cartello che indica se l'acqua è potabile."},
  {"topic": "la manutenzione dell'illuminazione pubblica", "term": "lampione storico",
   "defn": "un lampione il cui palo è stato installato prima del 1950",
   "op": "L'ufficio tecnico comunale ispeziona ogni lampione storico{r} ogni due anni.",
   "matter": "il contenuto del verbale di ispezione",
   "op2": "Ogni ispezione è documentata da un verbale redatto secondo il regolamento adottato ai sensi dell'articolo {k}.",
   "proc": "Un lampione risultato instabile è spento e messo in sicurezza entro quarantotto ore.",
   "op3": "Se un'ispezione rileva un difetto, si applica l'articolo {k}.",
   "f1": "I lampioni sono accesi entro trenta minuti dal tramonto.",
   "f2": "L'ufficio tecnico tiene una mappa di tutti i punti luce."},
  {"topic": "la vigilanza sui ponti delle strade comunali", "term": "ponte minore",
   "defn": "un ponte con una luce inferiore a dodici metri",
   "op": "L'ente stradale determina la portata di ogni ponte minore{r}.",
   "matter": "il metodo di determinazione della portata",
   "op2": "La portata è determinata con il metodo stabilito dal regolamento adottato ai sensi dell'articolo {k}.",
   "proc": "Se la portata di un ponte non è stata determinata, si applica un limite provvisorio di tre tonnellate.",
   "op3": "In attesa della determinazione della portata, al ponte si applica l'articolo {k}.",
   "f1": "Ogni ponte reca una targa con il proprio numero identificativo.",
   "f2": "L'ente stradale pulisce ogni primavera le bocchette di scarico dei ponti."},
  {"topic": "la sicurezza delle attrezzature nei parchi giochi pubblici", "term": "struttura di gioco fissa",
   "defn": "qualsiasi attrezzatura da gioco ancorata al suolo in un parco giochi pubblico",
   "op": "L'amministrazione dei parchi fa esaminare ogni struttura di gioco fissa{r} una volta l'anno.",
   "matter": "i requisiti professionali degli ispettori",
   "op2": "Gli esami sono svolti da ispettori in possesso dei requisiti stabiliti dal regolamento adottato ai sensi dell'articolo {k}.",
   "proc": "Un'attrezzatura giudicata non sicura è recintata il giorno stesso dell'esame.",
   "op3": "L'articolo {k} si applica a ogni attrezzatura giudicata non sicura durante un esame.",
   "f1": "I parchi giochi sono aperti dall'alba al tramonto.",
   "f2": "Ogni parco giochi espone il numero di telefono dell'amministrazione dei parchi."},
 ],
}

LANG["es"] = {
 "art": "Artículo",
 "purpose": "La presente ley regula {topic}.",
 "def": "A los efectos de la presente ley, se entiende por «{term}» {defn}.",
 "within": " en el sentido del artículo {d}",
 "deleg": "El ministerio competente establecerá por reglamento {m}.",
 "eif_all": "La presente ley entrará en vigor el {D1}.",
 "eif_exc": "La presente ley entrará en vigor el {D1}, salvo el artículo {x}, que entrará en vigor el {D2}.",
 "eif_exc2": "La presente ley entrará en vigor el {D1}, salvo los artículos {x} y {y}, que entrarán en vigor el {D2}.",
 "derog": "No obstante lo dispuesto en el artículo {e}, el artículo {x} entrará en vigor el {D2}.",
 "from": "El artículo {x} será de aplicación a partir del {D2}.",
 "trans": "Hasta el {D2}, a efectos del artículo {o}, se entiende por «{term}» {defn}.",
 "rep": "Queda derogado el artículo {k}.",
 "rep_from": "Queda derogado el artículo {k} con efectos desde el {D}.",
 "rep_none": "Queda derogado el artículo {k}, sin que se sustituya por otra disposición.",
 "rep_two": "Quedan derogados los artículos {k} y {j}.",
 "rep_body": "(Derogado)",
 "rep_repl": "El artículo {k} queda redactado como sigue: «{txt}»",
 "save": "Los reglamentos dictados en virtud del artículo {k} antes de su derogación seguirán vigentes hasta su sustitución.",
 "cease": "El artículo {o} dejará de surtir efectos el {D}.",
 "dom": [
  {"topic": "el uso de los amarres en los puertos públicos", "term": "amarre de larga estancia",
   "defn": "el amarre asignado a una misma embarcación durante más de noventa días consecutivos",
   "op": "La oficina del puerto llevará un registro de cada amarre de larga estancia{r}.",
   "matter": "la forma del registro de amarres",
   "op2": "El registro se llevará en la forma que establezca el reglamento dictado en virtud del artículo {k}.",
   "proc": "Cuando un amarre permanezca desocupado durante treinta días, la oficina del puerto podrá reasignarlo con un preaviso de catorce días.",
   "op3": "Antes de reasignar un amarre, la oficina del puerto seguirá el procedimiento del artículo {k}.",
   "f1": "La oficina del puerto expondrá su horario en cada entrada del puerto.",
   "f2": "Cada puerto expondrá un plano de sus amarres."},
  {"topic": "el control de las fuentes públicas de agua potable", "term": "fuente controlada",
   "defn": "la fuente pública conectada a la red de agua potable",
   "op": "La autoridad del agua tomará muestras de cada fuente controlada{r} al menos cuatro veces al año.",
   "matter": "los métodos de muestreo y análisis",
   "op2": "Las muestras se analizarán con los métodos que establezca el reglamento dictado en virtud del artículo {k}.",
   "proc": "Cuando una muestra supere un valor límite, la fuente se cerrará hasta que una segunda muestra sea conforme.",
   "op3": "El artículo {k} se aplicará a toda fuente de la que se tomen muestras con arreglo a la presente ley.",
   "f1": "La autoridad del agua publicará cada trimestre los resultados de las muestras.",
   "f2": "Cada fuente llevará un cartel que indique si su agua es potable."},
  {"topic": "el mantenimiento del alumbrado público", "term": "farola histórica",
   "defn": "la farola cuyo poste se instaló antes de 1950",
   "op": "El servicio municipal de obras inspeccionará cada farola histórica{r} cada dos años.",
   "matter": "el contenido del acta de inspección",
   "op2": "Cada inspección constará en un acta redactada conforme al reglamento dictado en virtud del artículo {k}.",
   "proc": "La farola que resulte inestable se apagará y asegurará en el plazo de cuarenta y ocho horas.",
   "op3": "Cuando una inspección revele un defecto, será de aplicación el artículo {k}.",
   "f1": "Las farolas se encenderán a más tardar treinta minutos después de la puesta del sol.",
   "f2": "El servicio de obras llevará un plano de todos los puntos de luz."},
  {"topic": "la vigilancia de los puentes de los caminos municipales", "term": "puente menor",
   "defn": "el puente con una luz inferior a doce metros",
   "op": "La autoridad de carreteras determinará la carga admisible de cada puente menor{r}.",
   "matter": "el método para determinar la carga admisible",
   "op2": "La carga admisible se determinará con el método que establezca el reglamento dictado en virtud del artículo {k}.",
   "proc": "Mientras no se haya determinado la carga admisible de un puente, se aplicará un límite provisional de tres toneladas.",
   "op3": "Hasta que se determine su carga admisible, se aplicará al puente el artículo {k}.",
   "f1": "Cada puente llevará una placa con su número de identificación.",
   "f2": "La autoridad de carreteras limpiará cada primavera los desagües de los puentes."},
  {"topic": "la seguridad de los equipos de los parques infantiles públicos", "term": "estructura de juego fija",
   "defn": "todo equipo de juego anclado al suelo en un parque infantil público",
   "op": "La administración de parques hará examinar cada estructura de juego fija{r} una vez al año.",
   "matter": "la cualificación exigida a los inspectores",
   "op2": "Los exámenes los realizarán inspectores con la cualificación que establezca el reglamento dictado en virtud del artículo {k}.",
   "proc": "El equipo que resulte inseguro se vallará el mismo día del examen.",
   "op3": "El artículo {k} se aplicará a todo equipo que resulte inseguro en un examen.",
   "f1": "Los parques infantiles abrirán desde la salida hasta la puesta del sol.",
   "f2": "Cada parque infantil expondrá el teléfono de la administración de parques."},
 ],
}

LANG["nl"] = {
 "art": "Artikel",
 "purpose": "Deze wet regelt {topic}.",
 "def": "In deze wet wordt verstaan onder {term}: {defn}.",
 "within": " als bedoeld in artikel {d}",
 "deleg": "Bij ministeriële regeling worden regels gesteld over {m}.",
 "eif_all": "Deze wet treedt in werking op {D1}.",
 "eif_exc": "Deze wet treedt in werking op {D1}, met uitzondering van artikel {x}, dat in werking treedt op {D2}.",
 "eif_exc2": "Deze wet treedt in werking op {D1}, met uitzondering van de artikelen {x} en {y}, die in werking treden op {D2}.",
 "derog": "In afwijking van artikel {e} treedt artikel {x} in werking op {D2}.",
 "from": "Artikel {x} is van toepassing met ingang van {D2}.",
 "trans": "Tot {D2} wordt voor de toepassing van artikel {o} onder {term} verstaan: {defn}.",
 "rep": "Artikel {k} vervalt.",
 "rep_from": "Artikel {k} vervalt met ingang van {D}.",
 "rep_none": "Artikel {k} vervalt zonder vervanging.",
 "rep_two": "De artikelen {k} en {j} vervallen.",
 "rep_body": "(Vervallen)",
 "rep_repl": "Artikel {k} komt te luiden: \"{txt}\"",
 "save": "Regelingen die vóór het vervallen van artikel {k} op grond van dat artikel zijn vastgesteld, blijven van kracht totdat zij worden vervangen.",
 "cease": "Artikel {o} vervalt met ingang van {D}.",
 "dom": [
  {"topic": "het gebruik van ligplaatsen in openbare havens", "term": "vaste ligplaats",
   "defn": "een ligplaats die langer dan negentig aaneengesloten dagen aan hetzelfde vaartuig is toegewezen",
   "op": "Het havenkantoor houdt een register bij van elke vaste ligplaats{r}.",
   "matter": "de inrichting van het ligplaatsenregister",
   "op2": "Het register wordt ingericht overeenkomstig de regeling vastgesteld op grond van artikel {k}.",
   "proc": "Is een ligplaats dertig dagen onbezet, dan kan het havenkantoor haar na een aankondiging van veertien dagen opnieuw toewijzen.",
   "op3": "Voordat het havenkantoor een ligplaats opnieuw toewijst, volgt het de procedure van artikel {k}.",
   "f1": "Het havenkantoor maakt zijn openingstijden bekend bij elke haveningang.",
   "f2": "In elke haven hangt een plattegrond van de ligplaatsen."},
  {"topic": "de controle van openbare drinkwaterpunten", "term": "gecontroleerd tappunt",
   "defn": "een openbaar tappunt dat is aangesloten op het drinkwaternet",
   "op": "Het waterschap neemt ten minste vier keer per jaar monsters bij elk gecontroleerd tappunt{r}.",
   "matter": "de methoden van bemonstering en analyse",
   "op2": "De monsters worden geanalyseerd volgens de methoden van de regeling vastgesteld op grond van artikel {k}.",
   "proc": "Overschrijdt een monster een grenswaarde, dan wordt het tappunt gesloten totdat een tweede monster voldoet.",
   "op3": "Artikel {k} is van toepassing op elk tappunt waarbij op grond van deze wet monsters worden genomen.",
   "f1": "Het waterschap maakt elk kwartaal de uitkomsten van de monsters bekend.",
   "f2": "Bij elk tappunt staat een bord dat aangeeft of het water drinkbaar is."},
  {"topic": "het onderhoud van de openbare verlichting", "term": "historische lantaarn",
   "defn": "een straatlantaarn waarvan de mast vóór 1950 is geplaatst",
   "op": "De gemeentelijke dienst openbare werken inspecteert elke historische lantaarn{r} eens in de twee jaar.",
   "matter": "de inhoud van het inspectieverslag",
   "op2": "Van elke inspectie wordt een verslag opgemaakt overeenkomstig de regeling vastgesteld op grond van artikel {k}.",
   "proc": "Een lantaarn die niet stabiel blijkt, wordt binnen achtenveertig uur uitgeschakeld en beveiligd.",
   "op3": "Brengt een inspectie een gebrek aan het licht, dan is artikel {k} van toepassing.",
   "f1": "De lantaarns worden uiterlijk dertig minuten na zonsondergang ontstoken.",
   "f2": "De dienst openbare werken houdt een kaart bij van alle lichtpunten."},
  {"topic": "het toezicht op bruggen in gemeentelijke wegen", "term": "kleine brug",
   "defn": "een brug met een overspanning van minder dan twaalf meter",
   "op": "De wegbeheerder stelt het draagvermogen vast van elke kleine brug{r}.",
   "matter": "de methode voor het vaststellen van het draagvermogen",
   "op2": "Het draagvermogen wordt vastgesteld volgens de methode van de regeling vastgesteld op grond van artikel {k}.",
   "proc": "Zolang het draagvermogen van een brug niet is vastgesteld, geldt een voorlopige grens van drie ton.",
   "op3": "Zolang het draagvermogen niet is vastgesteld, is op de brug artikel {k} van toepassing.",
   "f1": "Elke brug draagt een plaat met haar identificatienummer.",
   "f2": "De wegbeheerder reinigt elk voorjaar de afvoeropeningen van de bruggen."},
  {"topic": "de veiligheid van toestellen op openbare speelplaatsen", "term": "vast speeltoestel",
   "defn": "elk speeltoestel dat op een openbare speelplaats in de grond is verankerd",
   "op": "Het parkbeheer laat elk vast speeltoestel{r} eenmaal per jaar keuren.",
   "matter": "de vakbekwaamheid van keurmeesters",
   "op2": "De keuringen worden verricht door keurmeesters met de vakbekwaamheid bepaald in de regeling vastgesteld op grond van artikel {k}.",
   "proc": "Een toestel dat onveilig blijkt, wordt op de dag van de keuring afgezet.",
   "op3": "Artikel {k} is van toepassing op elk toestel dat bij een keuring onveilig blijkt.",
   "f1": "Speelplaatsen zijn geopend van zonsopgang tot zonsondergang.",
   "f2": "Op elke speelplaats wordt het telefoonnummer van het parkbeheer vermeld."},
 ],
}

LANG["pl"] = {
 "art": "Art.",
 "purpose": "Ustawa określa {topic}.",
 "def": "Ilekroć w ustawie jest mowa o {term}, rozumie się przez to {defn}.",
 "within": " w rozumieniu art. {d}",
 "deleg": "Właściwy minister określi, w drodze rozporządzenia, {m}.",
 "eif_all": "Ustawa wchodzi w życie z dniem {D1}",
 "eif_exc": "Ustawa wchodzi w życie z dniem {D1}, z wyjątkiem art. {x}, który wchodzi w życie z dniem {D2}",
 "eif_exc2": "Ustawa wchodzi w życie z dniem {D1}, z wyjątkiem art. {x} i {y}, które wchodzą w życie z dniem {D2}",
 "derog": "Art. {x} wchodzi w życie z dniem {D2}, niezależnie od terminu określonego w art. {e}.",
 "from": "Art. {x} stosuje się od dnia {D2}",
 "trans": "Do dnia {D2}, ilekroć w art. {o} jest mowa o {term}, rozumie się przez to {defn}.",
 "rep": "Uchyla się art. {k}.",
 "rep_from": "Z dniem {D} uchyla się art. {k}.",
 "rep_none": "Uchyla się art. {k} bez wprowadzenia przepisu zastępującego.",
 "rep_two": "Uchyla się art. {k} i {j}.",
 "rep_body": "(uchylony)",
 "rep_repl": "Art. {k} otrzymuje brzmienie: „{txt}”",
 "save": "Rozporządzenia wydane na podstawie art. {k} przed jego uchyleniem zachowują moc do czasu wydania nowych przepisów.",
 "cease": "Art. {o} traci moc z dniem {D}",
 "dom": [
  {"topic": "zasady korzystania z miejsc postojowych w portach publicznych", "term": "stanowisku długoterminowym",
   "defn": "miejsce postojowe przydzielone temu samemu statkowi na okres dłuższy niż dziewięćdziesiąt kolejnych dni",
   "op": "Kapitanat portu prowadzi rejestr każdego stanowiska długoterminowego{r}.",
   "matter": "wzór rejestru miejsc postojowych",
   "op2": "Rejestr prowadzi się według wzoru określonego w rozporządzeniu wydanym na podstawie art. {k}.",
   "proc": "Jeżeli miejsce postojowe pozostaje niezajęte przez trzydzieści dni, kapitanat portu może je ponownie przydzielić po upływie czternastodniowego terminu od zawiadomienia.",
   "op3": "Przed ponownym przydzieleniem miejsca postojowego kapitanat portu stosuje tryb określony w art. {k}.",
   "f1": "Kapitanat portu podaje godziny urzędowania przy każdym wejściu do portu.",
   "f2": "W każdym porcie wywiesza się plan miejsc postojowych."},
  {"topic": "zasady kontroli publicznych zdrojów wody pitnej", "term": "zdroju kontrolowanym",
   "defn": "publiczny zdrój przyłączony do sieci wodociągowej",
   "op": "Organ do spraw wód pobiera próbki z każdego zdroju kontrolowanego{r} co najmniej cztery razy w roku.",
   "matter": "metody pobierania i badania próbek",
   "op2": "Próbki bada się metodami określonymi w rozporządzeniu wydanym na podstawie art. {k}.",
   "proc": "Jeżeli próbka przekracza wartość dopuszczalną, zdrój zamyka się do czasu, gdy kolejna próbka spełni wymagania.",
   "op3": "Art. {k} stosuje się do każdego zdroju, z którego pobiera się próbki na podstawie ustawy.",
   "f1": "Organ do spraw wód co kwartał podaje do publicznej wiadomości wyniki badań próbek.",
   "f2": "Przy każdym zdroju umieszcza się tablicę informującą, czy woda nadaje się do picia."},
  {"topic": "zasady utrzymania oświetlenia ulicznego", "term": "latarni zabytkowej",
   "defn": "latarnię uliczną, której słup zainstalowano przed rokiem 1950",
   "op": "Gminna służba techniczna dokonuje przeglądu każdej latarni zabytkowej{r} co dwa lata.",
   "matter": "zakres protokołu z przeglądu",
   "op2": "Z każdego przeglądu sporządza się protokół zgodnie z rozporządzeniem wydanym na podstawie art. {k}.",
   "proc": "Latarnię, która okazała się niestabilna, wyłącza się i zabezpiecza w ciągu czterdziestu ośmiu godzin.",
   "op3": "Jeżeli przegląd wykaże usterkę, stosuje się art. {k}.",
   "f1": "Latarnie włącza się nie później niż trzydzieści minut po zachodzie słońca.",
   "f2": "Gminna służba techniczna prowadzi mapę wszystkich punktów świetlnych."},
  {"topic": "zasady nadzoru nad mostami w ciągu dróg gminnych", "term": "moście małym",
   "defn": "most o rozpiętości mniejszej niż dwanaście metrów",
   "op": "Zarządca drogi ustala nośność każdego mostu małego{r}.",
   "matter": "metodę ustalania nośności",
   "op2": "Nośność ustala się metodą określoną w rozporządzeniu wydanym na podstawie art. {k}.",
   "proc": "Dopóki nośność mostu nie zostanie ustalona, obowiązuje tymczasowe ograniczenie do trzech ton.",
   "op3": "Do czasu ustalenia nośności do mostu stosuje się art. {k}.",
   "f1": "Na każdym moście umieszcza się tabliczkę z jego numerem identyfikacyjnym.",
   "f2": "Zarządca drogi każdej wiosny oczyszcza otwory odwadniające mostów."},
  {"topic": "zasady bezpieczeństwa urządzeń na publicznych placach zabaw", "term": "urządzeniu zabawowym stałym",
   "defn": "każde urządzenie do zabawy zakotwione w gruncie na publicznym placu zabaw",
   "op": "Zarząd terenów zieleni zleca raz w roku kontrolę każdego urządzenia zabawowego stałego{r}.",
   "matter": "kwalifikacje wymagane od kontrolerów",
   "op2": "Kontrole przeprowadzają kontrolerzy posiadający kwalifikacje określone w rozporządzeniu wydanym na podstawie art. {k}.",
   "proc": "Urządzenie uznane za niebezpieczne wygradza się w dniu kontroli.",
   "op3": "Art. {k} stosuje się do każdego urządzenia uznanego podczas kontroli za niebezpieczne.",
   "f1": "Place zabaw są otwarte od wschodu do zachodu słońca.",
   "f2": "Na każdym placu zabaw podaje się numer telefonu zarządu terenów zieleni."},
 ],
}

LANG["pt"] = {
 "art": "Artigo",
 "purpose": "A presente lei regula {topic}.",
 "def": "Para efeitos da presente lei, entende-se por «{term}» {defn}.",
 "within": " na aceção do artigo {d}.º",
 "deleg": "O ministério competente estabelece por regulamento {m}.",
 "eif_all": "A presente lei entra em vigor em {D1}.",
 "eif_exc": "A presente lei entra em vigor em {D1}, com exceção do artigo {x}.º, que entra em vigor em {D2}.",
 "eif_exc2": "A presente lei entra em vigor em {D1}, com exceção dos artigos {x}.º e {y}.º, que entram em vigor em {D2}.",
 "derog": "Em derrogação do disposto no artigo {e}.º, o artigo {x}.º entra em vigor em {D2}.",
 "from": "O artigo {x}.º é aplicável a partir de {D2}.",
 "trans": "Até {D2}, para efeitos do artigo {o}.º, entende-se por «{term}» {defn}.",
 "rep": "É revogado o artigo {k}.º",
 "rep_from": "É revogado o artigo {k}.º com efeitos a partir de {D}.",
 "rep_none": "É revogado o artigo {k}.º, sem substituição.",
 "rep_two": "São revogados os artigos {k}.º e {j}.º",
 "rep_body": "(Revogado)",
 "rep_repl": "O artigo {k}.º passa a ter a seguinte redação: «{txt}»",
 "save": "Os regulamentos aprovados ao abrigo do artigo {k}.º antes da sua revogação mantêm-se em vigor até à sua substituição.",
 "cease": "O artigo {o}.º deixa de produzir efeitos em {D}.",
 "dom": [
  {"topic": "a utilização dos postos de amarração nos portos públicos", "term": "posto de longa permanência",
   "defn": "o posto de amarração atribuído à mesma embarcação por mais de noventa dias consecutivos",
   "op": "A capitania do porto mantém um registo de cada posto de longa permanência{r}.",
   "matter": "a forma do registo dos postos de amarração",
   "op2": "O registo é mantido na forma fixada no regulamento aprovado ao abrigo do artigo {k}.º",
   "proc": "Quando um posto fique desocupado durante trinta dias, a capitania pode reatribuí-lo mediante aviso prévio de catorze dias.",
   "op3": "Antes de reatribuir um posto, a capitania segue o procedimento previsto no artigo {k}.º",
   "f1": "A capitania afixa o seu horário em cada entrada do porto.",
   "f2": "Cada porto afixa uma planta dos seus postos de amarração."},
  {"topic": "o controlo dos fontanários públicos de água potável", "term": "fontanário controlado",
   "defn": "o fontanário público ligado à rede de água potável",
   "op": "A autoridade da água recolhe amostras de cada fontanário controlado{r} pelo menos quatro vezes por ano.",
   "matter": "os métodos de recolha e análise de amostras",
   "op2": "As amostras são analisadas segundo os métodos fixados no regulamento aprovado ao abrigo do artigo {k}.º",
   "proc": "Quando uma amostra exceda um valor-limite, o fontanário é encerrado até que uma segunda amostra seja conforme.",
   "op3": "O artigo {k}.º aplica-se a todos os fontanários de que sejam recolhidas amostras nos termos da presente lei.",
   "f1": "A autoridade da água publica trimestralmente os resultados das amostras.",
   "f2": "Cada fontanário ostenta uma placa que indica se a água é potável."},
  {"topic": "a manutenção da iluminação pública", "term": "candeeiro histórico",
   "defn": "o candeeiro de rua cujo poste foi instalado antes de 1950",
   "op": "Os serviços municipais de obras inspecionam cada candeeiro histórico{r} de dois em dois anos.",
   "matter": "o conteúdo do relatório de inspeção",
   "op2": "Cada inspeção consta de um relatório elaborado nos termos do regulamento aprovado ao abrigo do artigo {k}.º",
   "proc": "O candeeiro que se revele instável é desligado e protegido no prazo de quarenta e oito horas.",
   "op3": "Quando a inspeção revele um defeito, é aplicável o artigo {k}.º",
   "f1": "Os candeeiros são acesos o mais tardar trinta minutos após o pôr do sol.",
   "f2": "Os serviços de obras mantêm uma planta de todos os pontos de luz."},
  {"topic": "a fiscalização das pontes das estradas municipais", "term": "pequena ponte",
   "defn": "a ponte com um vão inferior a doze metros",
   "op": "A entidade gestora da estrada determina a capacidade de carga de cada pequena ponte{r}.",
   "matter": "o método de determinação da capacidade de carga",
   "op2": "A capacidade de carga é determinada pelo método fixado no regulamento aprovado ao abrigo do artigo {k}.º",
   "proc": "Enquanto não for determinada a capacidade de carga de uma ponte, aplica-se um limite provisório de três toneladas.",
   "op3": "Até à determinação da sua capacidade de carga, aplica-se à ponte o artigo {k}.º",
   "f1": "Cada ponte ostenta uma placa com o seu número de identificação.",
   "f2": "A entidade gestora limpa todas as primaveras os orifícios de drenagem das pontes."},
  {"topic": "a segurança dos equipamentos dos parques infantis públicos", "term": "estrutura de jogo fixa",
   "defn": "qualquer equipamento de jogo fixado ao solo num parque infantil público",
   "op": "A administração dos parques manda examinar cada estrutura de jogo fixa{r} uma vez por ano.",
   "matter": "as qualificações exigidas aos inspetores",
   "op2": "Os exames são realizados por inspetores com as qualificações fixadas no regulamento aprovado ao abrigo do artigo {k}.º",
   "proc": "O equipamento considerado inseguro é vedado no próprio dia do exame.",
   "op3": "O artigo {k}.º aplica-se a todo o equipamento considerado inseguro num exame.",
   "f1": "Os parques infantis estão abertos do nascer ao pôr do sol.",
   "f2": "Cada parque infantil afixa o número de telefone da administração dos parques."},
 ],
}

# ---------------------------------------------------------------- layout
KINDS = {"def": ("D", "O"), "deleg": ("G", "O2"), "proc": ("PR", "O3")}


def base_blocks(L, dom, kind, rng, nfill):
    """Return ordered list of tags for the body (without final provisions)."""
    tags = []
    if rng.random() < 0.6:
        tags.append("P")
    tags.append("D")
    mid = ["O"]
    if kind == "deleg":
        mid += ["G", "O2"]
    elif kind == "proc":
        mid += ["PR", "O3"]
    fills = ["F1", "F2"][:nfill]
    mid += fills
    if rng.random() < 0.5:
        rng.shuffle(mid)
    tags += mid
    # sometimes put a filler right after the dependency target (adjacent numbers)
    t = KINDS[kind][0]
    if fills and rng.random() < 0.5:
        f = fills[0]
        tags.remove(f)
        tags.insert(tags.index(t) + 1, f)
    return tags


def render(L, dom, tags, special):
    """tags: list of tag names; special: dict tag -> callable(nums) for override."""
    nums = {t: i + 1 for i, t in enumerate(tags)}
    out = []
    for i, t in enumerate(tags):
        if t in special:
            txt = special[t](nums)
        else:
            txt = std_text(L, dom, t, nums)
        out.append([str(i + 1), txt])
    return out


def std_text(L, dom, t, n):
    if t == "P":
        return L["purpose"].format(topic=dom["topic"])
    if t == "D":
        return L["def"].format(term=dom["term"], defn=dom["defn"])
    if t == "O":
        r = L["within"].format(d=n["D"]) if "D" in n else ""
        return dom["op"].format(r=r)
    if t == "G":
        return L["deleg"].format(m=dom["matter"])
    if t == "O2":
        return dom["op2"].format(k=n["G"])
    if t == "PR":
        return dom["proc"]
    if t == "O3":
        return dom["op3"].format(k=n["PR"])
    if t in ("F1", "F2"):
        return dom[t.lower()]
    raise KeyError(t)


def pair2(a, b):
    a, b = sorted((a, b))
    return a, b


def mkdates(rng):
    d1 = _dt.date(rng.randint(2027, 2035), rng.randint(1, 12), 1)
    if rng.random() < 0.3:
        d1 = _dt.date(d1.year, 1, 1)
    d0 = add_months(d1, -rng.choice([1, 2, 3, 6]))
    d2 = add_months(d1, rng.choice([2, 3, 4, 6, 9, 12, 18, 24]))
    dm = add_months(d1, 1)          # strictly between d1 and d2 or before d2
    d3 = add_months(d2, rng.choice([1, 3, 6, 12]))
    return d0, d1, dm, d2, d3

# ---------------------------------------------------------------- nb-07
B07 = ["exc_target", "derog_target", "from_target", "exc_target_filler",
       "act_late_user_early", "exc_target_after_user_exc"]
G07_COMMON = ["same_date", "exc_both", "exc_user", "exc_filler", "from_user",
              "target_late_user_later", "derog_filler"]


def nb07_finals(L, dom, v, n, u, t, f, dates):
    """Return list of final-provision texts. u=user no, t=target no, f=filler no or None."""
    d0, d1, dm, d2, d3 = [fdate(L["_lang"], x) for x in dates]
    E = L
    if v == "exc_target":
        return [E["eif_exc"].format(D1=d1, x=t, D2=d2)]
    if v == "derog_target":
        return [E["eif_all"].format(D1=d1), E["derog"].format(e=n + 1, x=t, D2=d2)]
    if v == "from_target":
        return [E["eif_all"].format(D1=d1), E["from"].format(x=t, D2=d2)]
    if v == "exc_target_filler":
        a, b = pair2(t, f)
        return [E["eif_exc2"].format(D1=d1, x=a, y=b, D2=d2)]
    if v == "act_late_user_early":
        return [E["eif_exc"].format(D1=d2, x=u, D2=d1)]
    if v == "exc_target_after_user_exc":
        # user delayed to D2, target delayed even further to D3
        return [E["eif_exc"].format(D1=d1, x=u, D2=d2),
                E["from"].format(x=t, D2=d3)]
    # ---- clean
    if v == "same_date":
        return [E["eif_all"].format(D1=d1)]
    if v == "exc_both":
        a, b = pair2(t, u)
        return [E["eif_exc2"].format(D1=d1, x=a, y=b, D2=d2)]
    if v == "exc_user":
        return [E["eif_exc"].format(D1=d1, x=u, D2=d2)]
    if v == "exc_filler":
        return [E["eif_exc"].format(D1=d1, x=f, D2=d2)]
    if v == "from_user":
        return [E["eif_all"].format(D1=d1), E["from"].format(x=u, D2=d2)]
    if v == "target_late_user_later":
        return [E["eif_exc"].format(D1=d1, x=t, D2=d2),
                E["from"].format(x=u, D2=d3)]
    if v == "derog_filler":
        return [E["eif_all"].format(D1=d1), E["derog"].format(e=n + 1, x=f, D2=d2)]
    if v == "trans_def":
        o = u
        return [E["eif_exc"].format(D1=d1, x=t, D2=d2),
                E["trans"].format(D2=d2, o=o, term=dom["term"], defn=dom["defn"])]
    raise KeyError(v)


def finish(body, finals):
    out = [list(x) for x in body]
    for txt in finals:
        out.append([str(len(out) + 1), txt])
    return out

G07_BY_KIND = {
    "def": G07_COMMON + ["trans_def", "trans_def"],
    "deleg": G07_COMMON,
    "proc": G07_COMMON,
}


def _layout(L, dom, kind, rng):
    tags = base_blocks(L, dom, kind, rng, rng.choice([1, 2, 2]))
    if "F1" not in tags and "F2" not in tags:
        tags.append("F1")
    return tags


def nb07_pair(lang, rng, k):
    L = dict(LANG[lang]); L["_lang"] = lang
    dom = rng.choice(L["dom"])
    kind = rng.choice(["def", "def", "deleg", "proc"])
    tags = _layout(L, dom, kind, rng)
    tgt, usr = KINDS[kind]
    body = render(L, dom, tags, {})
    num = {t: i + 1 for i, t in enumerate(tags)}
    fill = num.get("F1", num.get("F2"))
    dates = mkdates(rng)
    bv = B07[k % len(B07)]
    gv = rng.choice(G07_BY_KIND[kind])
    n = len(body)
    bad = finish(body, nb07_finals(L, dom, bv, n, num[usr], num[tgt], fill, dates))
    good = finish(body, nb07_finals(L, dom, gv, n, num[usr], num[tgt], fill, dates))
    return bad, good, "%s/%s; control:%s" % (kind, bv, gv)


# ---------------------------------------------------------------- nb-08
B08 = ["rep_none_marked", "rep_plain_marked", "rep_from", "rep_two_filler",
       "rep_user_reenacted", "rep_before_user_ends"]
G08_COMMON = ["rep_filler", "rep_with_user", "replace_target", "user_ends_first",
              "no_repeal", "rep_filler_from"]
G08_BY_KIND = {
    "def": G08_COMMON,
    "deleg": G08_COMMON + ["save_regs", "save_regs", "save_regs"],
    "proc": G08_COMMON,
}


def nb08_build(L, dom, tags, kind, v, dates):
    lang = L["_lang"]
    num = {t: i + 1 for i, t in enumerate(tags)}
    tgt, usr = KINDS[kind]
    t, u = num[tgt], num[usr]
    f = num.get("F1", num.get("F2"))
    d0, d1, dm, d2, d3 = [fdate(lang, x) for x in dates]
    sp, fin = {}, []
    mark = lambda tag: sp.__setitem__(tag, lambda n: L["rep_body"])
    if v == "rep_none_marked":
        mark(tgt); fin = [L["rep_none"].format(k=t)]
    elif v == "rep_plain_marked":
        mark(tgt); fin = [L["rep"].format(k=t)]
    elif v == "rep_from":
        fin = [L["rep_from"].format(k=t, D=d2)]
    elif v == "rep_two_filler":
        a, b = pair2(t, f)
        mark(tgt); mark("F1" if "F1" in num else "F2")
        fin = [L["rep_two"].format(k=a, j=b)]
    elif v == "rep_user_reenacted":
        mark(tgt)
        fin = [L["rep"].format(k=t),
               L["rep_repl"].format(k=u, txt=std_text(L, dom, usr, num))]
    elif v == "rep_before_user_ends":
        fin = [L["rep_from"].format(k=t, D=d2), L["cease"].format(o=u, D=d3)]
    elif v == "rep_filler":
        mark("F1" if "F1" in num else "F2"); fin = [L["rep"].format(k=f)]
    elif v == "rep_filler_from":
        fin = [L["rep_from"].format(k=f, D=d2)]
    elif v == "rep_with_user":
        a, b = pair2(t, u)
        mark(tgt); mark(usr)
        fin = [L["rep_two"].format(k=a, j=b)]
    elif v == "replace_target":
        fin = [L["rep_repl"].format(k=t, txt=std_text(L, dom, tgt, num))]
    elif v == "user_ends_first":
        fin = [L["cease"].format(o=u, D=d2), L["rep_from"].format(k=t, D=d3)]
    elif v == "no_repeal":
        fin = []
    elif v == "save_regs":
        mark(tgt); fin = [L["rep"].format(k=t), L["save"].format(k=t)]
    else:
        raise KeyError(v)
    fin = fin + [L["eif_all"].format(D1=d1)]
    return finish(render(L, dom, tags, sp), fin)


def nb08_pair(lang, rng, k):
    L = dict(LANG[lang]); L["_lang"] = lang
    dom = rng.choice(L["dom"])
    kind = rng.choice(["def", "deleg", "deleg", "proc"])
    tags = _layout(L, dom, kind, rng)
    dates = mkdates(rng)
    bv = B08[k % len(B08)]
    gv = rng.choice(G08_BY_KIND[kind])
    bad = nb08_build(L, dom, tags, kind, bv, dates)
    good = nb08_build(L, dom, tags, kind, gv, dates)
    return bad, good, "%s/%s; control:%s" % (kind, bv, gv)

# ---------------------------------------------------------------- rows
def _key(x):
    return json.dumps(x, ensure_ascii=False)


def rows():
    seen = set()
    for typ, fn in (("nb-07", nb07_pair), ("nb-08", nb08_pair)):
        for lang in LANGS:
            rng = random.Random("%s|%s|%d" % (typ, lang, SEED))
            made, k, tries = 0, 0, 0
            while made < PER_TYPE_LANG:
                tries += 1
                if tries > 50 * PER_TYPE_LANG:
                    raise RuntimeError("cannot reach distinct count %s %s" % (typ, lang))
                bad, good, feat = fn(lang, rng, k)
                if lang == "pt":
                    bad = [[a, t.replace(".º.", ".º")] for a, t in bad]
                    good = [[a, t.replace(".º.", ".º")] for a, t in good]
                kb, kg = _key(bad), _key(good)
                if kb == kg or kb in seen or kg in seen:
                    continue
                seen.add(kb); seen.add(kg)
                k += 1; made += 1
                yield {"type": typ, "lang": lang,
                       "id": "%s-%s-%03d" % (typ, lang, made),
                       "bad": bad, "good": good, "feature": feat}


def _selfcheck():
    n, ids = 0, set()
    for r in rows():
        assert r["id"] not in ids
        ids.add(r["id"])
        for side in ("bad", "good"):
            for i, (no, txt) in enumerate(r[side]):
                assert no == str(i + 1) and no.isdigit() and no.isascii()
                assert txt and "{" not in txt and "}" not in txt, (r["id"], txt)
        n += 1
    return n


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--check":
        print("rows", _selfcheck())
    else:
        for r in rows():
            sys.stdout.write(json.dumps(r, ensure_ascii=False) + "\n")
