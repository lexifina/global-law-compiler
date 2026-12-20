"""Positive witnesses for a textual join, **not** a dictionary of equivalences.
A row says which words trigger examination of a common topic. Stems marked with *.
The carrier of a word, conditional force and scope still have to be checked by a reader.
"""
ls='en af fr de it nl'.split()
lex='''president president*|president*|président*|präsident* bundespräsident*|president*|voorzitter* president*
motion motion*|mosie*|motion*|misstrauensantrag*|mozion*|motie*
confidence confidence no-confidence non-confidence|vertroue wantroue|confiance défiance censure|misstrauen vertrauen|fiducia sfiducia|vertrouwen wantrouwen
council council*|raad|conseil*|rat rates nationalrat* bundesrat* ständerat*|consiglio consigli|raad raden
federal federal|federale|fédéral*|bundesrat* bundesversammlung* eidgenössisch* bundesgesetz*|federal*|federa*
national national|nasionale|national*|nationalrat* national*|nazional*|nationa*
assembly assembly|vergadering|assemblée|versammlung* bundesversammlung*|assemblea|vergadering
house house houses chamber*|huis huise kamer*|chambre*|kammer*|camer*|kamer*
senate senat*|senaat*|sénat*|senat*|senat*|senaat*
member member*|lid lede|membre*|mitglied*|membri membro|lid leden
king king|koning|roi|könig*|re|koning
person person persons everyone citizen*|persoon persone elkeen burger*|personne* citoyen*|person* bürger*|persona persone cittadin*|persoon personen burger*
province provincial province*|provinsia* provinsie*|province* provincial*|provinz*|provinc*|provinc*
canton canton*|kanton*|canton*|kanton*|canton*|kanton*
legislature legislature*|wetgewer*|législature*|legislatur*|legislatur*|legislatuur*
parliament parliament*|parlement*|parlement*|parlament*|parlament*|parlement*
government government*|regering*|gouvernement*|regierung*|governo governi|regering*
minister minister*|minister*|ministre*|minister*|ministr*|minister*
court court*|hof howe|cour tribunal tribunaux|gericht* bundesgericht*|corte tribunal*|hof rechtbank*
judge judge judges|regter*|juge juges|richter*|giudic*|rechter*
commission commission*|kommissie*|commission*|kommission*|commission*|commissie*
force force forces|mag magte|force*|kraft|vigore|kracht werking
part part|deel|partie|teil|parte|deel
section section sections article articles|artikel*|article*|artikel*|articol*|artikel*
proposal propos* bill bills request*|wetsontwerp* voorst* versoek*|proje* demand* propos*|vorlage* verlangen entwurf*|progett* chied* propost*|ontwerp* voorstel*
law law laws act legislation|wet*|loi lois législat*|gesetz* bundesgesetz*|legge leggi|wet* 
constitution constitution*|grondwet*|constitution*|verfassung* bundesverfassung*|costituzion*|grondwet*
initiative initiative*|inisiatief|initiative*|initiative* volksinitiative*|iniziativ*|initiatief*
partial partial|gedeeltelike|partiel*|teilrevision*|parzial*|gedeeltelijk*
total total full complete|volle*|total*|totalrevision*|total*|volledig*
publication publi*|publikasie* gepubliseer|publi*|veröffentlich*|pubblic*|bekendmaking*
revision revis*|hersien*|révis*|revision* teilrevision* totalrevision*|revision*|herzien*
office office* term terms mandate*|amp* termyn*|mandat* fonction*|amt amtes amtsdauer* amtszeit*|carica mandat*|ambt* mandaat*
election elect* elected|verkies* gekies|élect* élu*|wahl* gewählt* wähl*|elett* elezion*|verki* gekozen
vote vot* suffrage|stem* kiesreg|vot* suffrage* scrutin*|stimm* abstimm*|vot*|stem*
renew renew*|hernu*|renouvel*|erneuer* gesamterneuer*|rinnov*|vernieuw*
application appl*|aansoek*|saisi* requête* demande*|antrag*|domand*|verzoek*
receipt recei*|ontvang*|réception reçu*|erhalt*|ricev*|ontvang*
assent assent* sign*|bekragtig* onderteken*|sign* sanction*|genehmig*|sanzion*|bekrachtig*
approval approv* adopt*|aangeneem aanvaar*|adopt* approuv* approbation*|beschluss*|approv*|aangenomen
promulgation promulg*|afkondig*|promul*|verkünd*|promul*|afkondig*
session session* sitting*|sitting*|session* séance*|sitzung* session*|session*|zitting*
dissolution dissol*|ontbind*|dissou* dissol*|auflös*|sciogl*|ontbind*
emergency emergenc*|nood*|urgence*|notstand*|emergenz*|nood*
detention detain* detent*|aanhou* aangehou|déten* détention*|haft*|detenzion*|hechtenis*
prison prison* imprison*|gevang*|prison* emprison*|gefängnis*|reclusione|gevangenis*
residence residen*|woon*|résid* domicile*|wohnsitz*|domicili* residen*|woon*
expiry expir*|verstryk*|expir*|ablauf*|scadenz*|verstrijk*
repeal repeal*|herroep*|abrog*|aufgehoben|abrog*|opgeheven
age age aged ages majority|ouderdom meerde*|âge âgé* majorité majeur*|alter* altersjahr* vollendet*|età maggiorenn* compiut*|leeftijd* meerderjarig* oud
start following after since from|na vanaf sedert|après dès depuis suivant* compter|nach seit vom|dopo dalla dal|na sedert vanaf
prior before preceding prior|voor vooraf*|avant précéd*|vor|prima|voor
within within|binne|dans délai|innert innerhalb frist|entro termine|binnen termijn
minimum least minimum less|minstens minste|moins minimum|mindestens|almeno minimo|minste minstens
maximum maximum exceed exceeding longer than|hoogstens langer|maximum plus dépasse*|höchstens länger|massimo oltre più|langer hoogste hoogstens
period period time|tydperk*|période* durée*|dauer*|durata periodo|periode* duur*
interval every each|elke|tous toutes chaque|alle jeder|ogni|elke'''
L={l:{} for l in ls}
for line in lex.splitlines():
 k,forms=line.split(' ',1)
 for l,forms in zip(ls,forms.split('|'),strict=True):
  for f in forms.split(): L[l].setdefault(k,[]).append(f)
relation=set('age start prior within minimum maximum period interval'.split())
core=set('election vote renewal renew dissolution detention emergency residence initiative revision expiry publication promulgation approval assent receipt application prison repeal confidence session motion office'.split())
weak=set('person member house force part section proposal law constitution national federal'.split())
