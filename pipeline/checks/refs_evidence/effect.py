"""Positive dependencies on the cited norm; a numbered paragraph alone is insufficient."""
import re
from lawlint.detectors.refdata import EU_TITLE
# Syntactic links: subordinate the action to the target, incorporate a definition,
# condition or procedure, or expressly apply the target. Not just a shared paragraph.
HOOK={
 'fr':r'''en (?:application|vertu|exécution|conformité)|(?:conformément|conformes?|prévue?s?|définie?s?|mentionnée?s?|énumérée?s?|fixée?s?|visée?s?|soumis(?:es?)?|déterminée?s?|figurant|figurent|précisée?s?|listée?s?|établie?s?|renvoi|satisfai\w*|répon\w*) (?:aux?|à|dans|par)|au (?:sens|titre|regard)|selon|telle?s? que|par dérogation|respect\w* (?:les?|la|des?|du)|(?:dispositions?|prescriptions?|conditions?|exigences?|règles?|critères?|procédures?|définitions?|normes?|limites?|modalités?) (?:du|de|fixé\w*|prév\w*|défini\w*)|pour l.application|sans préjudice|sur (?:la|le) (?:base|fondement)|relevant (?:de|du)|s.appliqu\w*|applicables? (?:en|à|selon)|(?:doit|doivent) (?:être |se )?(?:respect\w*|rempl\w*|appliqu\w*)''',
 'de':r'''gemä(?:ß|ss)|nach (?:maßgabe|art(?:ikel)?|anhang|der|den|dem|absatz|§)|im sinne|im sinn|in verbindung mit|in anwendung|entsprechend|unbeschadet|unter (?:den|beachtung)|abweichend|auf (?:grund|der grundlage)|vorschriften|voraussetzungen|anforderungen|bestimmungen|im rahmen|einhaltung|anwendung|einzuhalten|gelten (?:für|die)''',
 'en':r'''in (?:accordance|compliance|conformity|connection) with|as (?:defined|provided|specified|laid down|required|set out|referred to)|within the meaning|in pursuance of|for the purposes of|pursuant to|under (?:the|article|regulation|council|directive|commission|annex)|shall (?:have|be|comply|apply)|must (?:comply|be|satisfy)|(?:complies|compliant|consistent|comply) with|subject to|without prejudice|(?:requirements|conditions|provisions|scope|definitions|meaning|terms|obligations|rules) of''',
 'es':r'''de (?:conformidad|acuerdo) con|(?:en|para) (?:aplicación|cumplimiento|virtud)|conforme (?:a|al)|según|deberán?|establecid\w*|contemplad\w*|previst\w*|definid\w*|regulad\w*|mencionad\w*|dispuest\w*|a (?:los )?efectos|a que se refiere|en el (?:sentido|marco)|sin perjuicio|cumplir\w*|se aplicará\w*|requisitos del|incluid[oa]s? en|exigid[oa]s? (?:en|por)|recogid[oa]s? en|que figuran|en cumplimiento|enumerad[oa]s? en|indicad[oa]s? en|dar cumplimiento|cumplimiento de|a que (?:se refiere|hace referencia)''',
 'nl':r'''overeenkomstig|als (?:bedoeld|omschreven|genoemd|bepaald)|zoals (?:bedoeld|omschreven|genoemd|bepaald)|in (?:de zin|afwijking|overeenstemming)|(?:op|van) grond van|krachtens|volgens|ingevolge|gelet op artikel|ter uitvoering van|(?:bedoeld|vastgesteld|aangewezen|genoemd|opgenomen|neergelegd|vermeld|omschreven) (?:in|bij|op)|voldo\w+ aan|met inachtneming van|van toepassing|onverminderd|vereisten van|toepassing van''',
 'it':r'''ai (?:sensi|fini)|in (?:conformità|attuazione|applicazione|deroga)|di cui|conform\w+ (?:a\w*|al)|secondo|nel rispetto|previst\w*|richiest\w*|definit\w*|stabilit\w*|indicat\w*|si applica\w*|a norma|fatto salvo|disposizioni del''',
 'pt':r'''nos termos|de acordo com|em (?:conformidade|aplicação|execução|derrogação)|para (?:os )?efeitos|ao abrigo|de que trata|previst\w*|estabelecid\w*|referid\w*|definid\w*|indicad\w*|a que se refere|sem prejuízo|disposições do''',
 'pl':r'''zgodnie z|na (?:podstawie|zasadach)|o któr\w+ mowa|w rozumieniu|wymagani\w*|określon\w*|wymienion\w*|wskazan\w*|przewidzian\w*|dotycz\w*|przepis\w*|stosuje się|w zakresie|z zastrzeżeniem''',
 'cs':r'''podle|v souladu s|ve smyslu|na základě|stanoven\w*|uveden\w*|požadavk\w*|vymezen\w*|obsažen\w*|použij\w*|v rozporu s''',
 'sk':r'''podľa|v súlade s|v zmysle|na základe|ustanoven\w*|uveden\w*|požiadav\w*|vymedzen\w*|obsiahnut\w*|použij\w*|v rozpore s''',
 'sv':r'''enligt|i enlighet med|i fråga om|med stöd av|som avses|i den mening|som anges|med tillämpning|bestämmelserna i|med undantag|tillämpar\w*|kraven i|följer av|omfattas av''',
 'da':r'''i (?:henhold|medfør)|som (?:anført|omhandlet|defineret)|efter artikel|ved anvendelse|i overensstemmelse|bestemmelserne i|jf|i medfør af''',
 'sl':r'''v skladu|na podlagi|v smislu|iz člena|iz (?:priloge|uredbe)|določen\w*|po določbah|kot (?:je|so)|ne glede na''',
 'fi':r'''mukaan|tarkoitettu\w*|säädet\w*|vaatimuk\w*|nojalla|mukais\w*|sovelletaan|edellyt\w*|määritel\w*''',
 'et':r'''vastavalt|kohaselt|alusel|tähenduses|sätestatud|nimetatud|ettenähtud|kehtestatud|kohaldatakse|lähtudes|kooskõlas''',
}
HOOK={k:re.compile(r'(?i)\b(?:'+v+r')\b') for k,v in HOOK.items()}
SUBJECT=re.compile(r'''(?ix)\b(?:sont\s+applicables?|est\s+applicable|s.appliqu(?:e|ent)|est\s+fixé\w*|is\s+to\s+be|shall\s+(?:apply|be)|must\s+be|applies|findet\s+anwendung|anzuwenden|gilt|ist\s+anzuwenden|is\s+van\s+toepassing|se\s+aplicará|è\s+applicabile|si\s+applica|sovelletaan|kohaldatakse)\b''')
RETRO=re.compile(r'''(?ix)\b(?:
  auparavant|précédent\w*|antérieur\w*|au\s+moment\s+de|avant\s+(?:l.|la)|à\s+partir\s+du\s+\d+|à\s+compter\s+du\s+\d+|jusqu.en|(?:ont|ayant|avaient|auraient)\s+été|déjà|prise?s?\s+en\s+application|en\s+vigueur\s+le|fabriqué\w*\s+selon|mis\w*\s+en\s+circulation|transposant|approuvé\w*|relatif\s+à\s+l.intégration|est\s+ouvert|(?:programme|plan)\s+(?:communautaire|national)|indemnisé\w*|
  (?:war(?:en)?|wurde\w*|bislang|vormals|vorher|bisher\w*|erteilt\w*|bereits|bis\s+(?:zum|zur)|aufgrund\s+früherer|mit\s+diesem\s+bundesgesetz|umgesetzt|still?legung|wiederbepflanzung\w*)|
  voorheen|bestaande|reeds|toelichting|invoeringswet|uiterlijk|termijn\s+voor|voortvloeien|ecli|hvj|arrest|
  regidas|precedentes|anterior(?:es|mente)?|concedid\w*|fueran|antes\s+de|hayan\s+sido|until|was|were|previous\w*|prior\s+to|before\s+the|already|has\s+been|have\s+been|had\s+been|
  dotychczasow\w*|przed\s+dniem|uprzednio|pridobljene|nadomestitvi|tidigare|före\s+(?:den|ikraftträdandet)|redan|fortsätter|ansökningar|ennen|aikaisemm\w*|voimaan\s+tullessa|varem|enne|seni|
  continuano|vigent\w*\s+alla\s+data|precedent\w*|anteriorment\w*|continua\w*\s+a|anterior\w+\s+à|mantêm|até\s+(?:ao|à|\d+)|naďalej|doteraj\w*|dosavadn\w*|přede\s+dnem|pred\s+dňom|zůstáv\w*|použije\s+se\s+i|hidtil|fortsat)\b''')
MIX=re.compile(r'''(?ix)\b(?:ou|o|oder|or|of|eller|lub|või|tai|nebo|ali|alebo)\s+(?:(?:de[rnsm]?|die|la|le|du|het|the|el|il|das|en|den|selon|à|au|nach|d[’']|rådets|kommissionens)\s+){0,4}(?:dire[cg]tiv\w*|richtl\w+|r[ií]chtl\w+|förordn\w+|regul\w*|regol\w*|r[eè]gl\w*|verord\w*|rozporz\w*|\d+\s*/)|(?:en\s+dernier\s+lieu|complétant|portant\s+(?:adaptation|modification)|zur\s+durchführung|uzupełniaj\w*|uchylają\w*|izvajanju|executing|om\s+upphävande|sulla\s+modifica|que\s+altera)\b''')

# Ambiguous dependency when another numbered instrument can supply the rule.
OTHER=re.compile(r'(?i)(?:\b\d{1,4}\s*/\s*\d{1,4}\b|\b3(?:19|20)\d\d[RLD]\d{4})')
ALT=re.compile(r'(?i)\b(?:ou|o|oder|or|of|eller|lub|või|tai|nebo|ali|alebo|alternativ\w*)\b|(?:^|[;:\s])\(?[a-h1-9]\s*[)°]')
TEMP=re.compile(r'''(?ix)\b(?:covid\S*|pandémi\w*|vigilance\s+sanitaire|état\s+d.urgence|pomocy|wsparci\w*|a\s+más\s+tardar|er\s+blevet|var\s+blevet|blev|har\s+været|(?:aient|ait|auront|aura|avait|a)\s+été|(?:peut|peuvent)\s+être\s+appliqué\w*)\b''')
OR=dict(zip('fr de en es nl it pt pl cs sk sv da sl fi et'.split(),'ou oder or o of o ou lub nebo alebo eller eller ali tai või'.split()))
def uncertainty(t,a,b,title,lang):
    before=' '.join(t[max(0,a-380):a].split());after=' '.join(t[b:b+380].split());near=before+' '+after
    if TEMP.search(near) or TEMP.search(title) or TEMP.search(' '.join(t[:420].split())):return 'duration-or-prior-application'
    if (OTHER.search(near) and any(x[0].lower()==OR.get(lang) for x in ALT.finditer(before[-130:]+' '+after[:135]))):return 'alternative'
    if OTHER.search(before) and re.search(r'(?i)\b(?:z\s+dne|du|of|vom|de|del|van|z\s+dnia)\s+\d{1,2}\.?\s+(?:\w+\s+){1,3}(?:19|20)\d\d\b',before) and re.search(r'(?i)\b(?:UL|JO|OJ|ABl\.?|PB|ELT|DO|Dz\.?\s*U\.?)\s+L\b',after):return 'nested-publication'

def effect(x,title,t,a,b):
    if veto:=uncertainty(t,a,b,title,x['lang']):return veto
    lang=x['lang'];rx=HOOK.get(lang)
    if not rx:return 'language-unsettled'
    # Stop at strong punctuation or a sentence boundary, not e.g. Art. 5, § 3 or an acronym.
    before=' '.join(t[max(a-420,0):a].split());after=' '.join(t[b:b+430].split())
    lead=re.split(r'(?:[;!?]|(?<=[a-zà-ž]{4})\.\s+(?=[A-ZÀ-Ž]))',before)[-1][-220:]
    trail=re.split(r'(?:[;!?]|(?<=[a-zà-ž]{4})\.\s+(?=[A-ZÀ-Ž]))',after)[0][:165]
    if EU_TITLE.search(before[-270:]) or MIX.search(before[-240:]+' '+after[:250]) or MIX.search(lead.replace('- ','')):return 'nested-or-alternative'
    if RETRO.search(before+' '+after) or RETRO.search(title):return 'historical-or-one-off'
    if re.search(r'(?i)\b(?:programm\w*|campagne|aide\w*|subvention\w*|indemnisation|approbation|allocation|ondersteuning|bewilligung|förder\w*|beihilfe\w*|zahlungen|wijnjaar|programme|grant|scheme|pomocy|wsparci\w*|kris\w*|\w*stöd|ayudas?)\b',title):return 'potential-duration'
    if rx.search(lead) or SUBJECT.search(trail[:82]) or (lang in ('fi','et') and rx.search(trail)):return None
    return 'no-direct-dependency'
