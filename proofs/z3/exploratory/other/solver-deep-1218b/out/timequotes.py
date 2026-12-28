# proof-id: pf-a7df5f37c5de
# not-a-proof: collects the quoted provisions from the store; no claim about a law
import json
p=json.load(open('source.json'))['p']
for k,terms in dict(B7=['Wahlberechtigt'], B8=['Wählbar sind'],B1=['In Betrieben mit'],B13=['Außerhalb','6. im Betrieb'],B17=['Besteht weder','Zu dieser'],B17a=['3. In den'],W28=['Zu der Wahlversammlung','Der Arbeitgeber'],W29=['Der Wahlvorstand'],B9=['21 bis 50'],B14a=['In Betrieben mit in der Regel fünf bis 100'],B14=['In Betrieben mit in der Regel bis zu 20'],W30=['Unmittelbar nach','Einsprüche'],W31=['Im Anschluss','3. dass nur','11. Ort'],W33=['Die Wahl des Betriebsrats erfolgt'],W34=['Die Wählerin oder der Wähler kann'],W41=['Für die Berechnung','Mit der Bestimmung'],G187=['Ist für den Anfang'],G188=['Eine nach Tagen'],G193=['Ist an einem'],W4=['Über Einsprüche']).items():
 print('**'+k[0]+' §'+k[1:]+' · '+p[k]['place']['provision_key']+'**\n')
 for t in terms:print('> '+next((l for l in p[k]['text'].splitlines() if l.startswith(t)),'MISSING:'+k+t)+'\n')
