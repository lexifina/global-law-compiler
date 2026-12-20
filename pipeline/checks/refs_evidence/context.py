"""Context exclusions applied independently of the target and the reader labels."""
from source import *
from unicodedata import normalize
from extra import supplementary
G=T.G
# Location evidence, not mentions of an annex in the text of an article.
ANNEX=re.compile(r'(?i)^(?:annex(?:es?|os?)?|appendix|schedule|anexo|bijlage|anlage|anhang|załącznik|příloha|lisa|bilag\w*|allegat[oi]|anexa|priedas|melléklet|priloga|liite|приложение)\b')
RECITAL=re.compile(r'(?i)^(?:whereas|considerando|considérant|vu(?:e)?s?|vist[oa]|gezien|overwegende|having regard|gestützt auf|in erwägung|preamble|préambule|preambolo|exposé des motifs|preámbulo|motivering|begr[uü]ndung|explanatory note)\b')
NOTES=re.compile(r'(?i)^(?:note[s]?\b|footnote|endnote|notas?\b|fußnote|fussnote|noter\b|quellen|anmerkung|allikad|õigusaktide loetelu|przypis|poznámk|o?dkazy|bronnen|bibliograph|références?\b|sources?\b|references\b|implementation table|tabel(?:la|le)?\s+de concordance|table de concordance|transposition (?:des|de la|de directives)|eu[- ]recht|umsetzung von |wdrożenie dyrektyw|informa[ct]\w*\s+(?:o|za)|euroopa liidu õigusest tulenev|vastavus)')
TRANS=re.compile(r'(?i)\b(?:transit(?:oire|ional|oria|orio|ória|ório|ie)\w*|saving(?:s)?|grandfather\w*|histor(?:ical|ique|isch|isch[er]|ik|isch[ea]n|ial)\w*|abrogation|repeal(?:s|ed)?|revocation(?:s)?|dispositions? (?:antérieures?|temporaires?)|derogatori[ao]\w*|[üu]bergang\w*|[a-zäöüß]*übergangs\w*|außerkrafttreten|aufhebung|overgang\w*|intrekking|przejściow\w*|uchylenie|přechodn\w*|zrušovací|[üu]lemine[kc]\w*|kehtetuks tunnistamine|pr[eé]hodn\w*|överg[åa]ng\w*|overgangs\w*|siirtym\w*|преходн\w*|átmeneti|prijelazn\w*|przechodn\w*|pārejas|pereinam\w*|μεταβατικ\w*)\b')
SAVINGS=re.compile(r'''(?ix)\b(?:
    (?:shall|will|to)\s+(?:still\s+apply|continue\s+(?:in\s+force|to\s+be)|remain\s+applicable|have\s+effect\s+as\s+if)|as\s+(?:it|they)\s+(?:stood|applied|had\s+effect)|in\s+force\s+(?:immediately|before|prior)|despite\s+the\s+repeal|notwithstanding\s+(?:its|the)\s+revocation|
    (?:rest\w+|demeur\w+|continu\w+)\s+(?:toutefois\s+)?(?:à|de|en\s+vigueur|applicables?)|dans\s+(?:sa|leur)\s+(?:rédaction|version)\s+(?:antérieure|en\s+vigueur\s+(?:avant|au)|applicable\s+au)|nonobstant\s+(?:l[’']|son\s+)abrogation|
    (?:continue?a|seguirá\w*|siguen|sigue|seguirán|continuar\w*)\s+(?:siendo|aplicándo\w*|en\s+vigor|de\s+aplicación|a\s+aplicar\w*)|en\s+su\s+redacción\s+anterior|
    weiterhin\s+(?:gelten|gilt|anzuwenden|anwendbar|anwendung)|(?:weiter|fort)g(?:ilt|elt\w*)|bleib\w+\s+(?:anwendbar|in\s+kraft|weiterhin)|(?:in\s+der|in\s+ihrer)\s+(?:bis|am|vor)\s|(?:in\s+der|nach\s+der)\s+(?:alten|früheren)\s+fassung|(?:gilt|gelten)\s+.*?\b(?:fort|weiterhin)\b|
    (?:blijft|blijven)\s+(?:van\s+(?:toepassing|kracht)|gelden)|zoals\s+(?:die|deze|dit|dat)\s+(?:luidde\w*|gold\w*)|zoals\s+(?:geldend|luidend)\s+op|
    (?:stosuje\s+się|stosować)\s+(?:nadal|przepisy\s+dotychczasowe)|w\s+brzmieniu\s+(?:dotychczasowym|obowiązującym\s+(?:przed|w\s+dniu))|zachowuj\w*\s+moc|ve\s+znění\s+účinném\s+(?:přede|ke)|nadále\s+(?:použije|platí)|
    jääv\w*\s+kehtima|jätkuvalt\s+kohald\w*|gäller\s+fortfarande|alltjämt\s+gälla|fortsat\s+anvendelse|continu\w*\s+ad\s+applicarsi|rimane\s+in\s+vigore|continua\s+să\s+se\s+aplice|edelleen\s+sovelletaan|edasi\s+kohald\w*|se\s+še\s+naprej\s+uporablja)\b''')
HISTORY=re.compile(r'''(?ix)\b(?:until\s+(?:\d{1,2}\s+\w+\s+)?(?:19|20)\d\d|prior\s+to\s+the\s+(?:repeal|entry)|before\s+(?:the\s+entry|\d{1,2}\s+\w+\s+(?:19|20)\d\d)|formerly|previously|abrogée?\s+par|antérieurement\s+(?:au|à)|(?:jusqu[’']au|avant\s+le)\s+\d{1,2}(?:er)?\s+\w+\s+(?:19|20)\d\d|dérogation\s+transitoire|aufgehoben\s+durch|bis\s+zum\s+\d{1,2}\.\s*\w+\s+(?:19|20)\d\d|hasta\s+el\s+\d{1,2}\s+de\s+\w+\s+de\s+(?:19|20)\d\d|anterioridad\s+a\s+la\s+entrada|derogad[ao]\s+por|aangegaan\s+voor|vóór\s+\d+\s+\w+\s+(?:19|20)\d\d|przed\s+dniem\s+wejścia|do\s+dnia\s+\d+\s+\w+\s+(?:19|20)\d\d|enne\s+\d+\.\s+\w+\s+(?:19|20)\d\d)\b''')
BODY=re.compile(r'^(?:art(?:icle)?|par|para|sec(?:tion)?|reg|ar|s|rule|cl|§):(?:[a-z]*[-. ]*)?(?:[0-9]+|[ivxlcdm]+\b|unique\b|unico\b|unique$|erster\b)',re.I)
FOOT=re.compile(r'(?i)^\s*(?:\[\^?\d+\]:?|\*{1,4}|\^\d+|\d+\)|\(\d+\)|\d+\.?|¹|²|³)\s*(?:nõukogu|euroopa|komisjoni|directive\w*|r[eè]glement|dire[cg]tiva|verordnung|richtlinie|regulation|rozporządzenie|dyrektywa|směrnice|nařízení|rådets|kommissionens|european parliament|commission|council)\b')
JOURNAL=re.compile(r'(?i)\b(?:JO(?:UE)?|OJ|(?:eü|el)t|Dz\.?\s*U\.?\s*U?E?|ABl\.?|Úř\.\s+věst\.|PB|EUT|EFT|DO(?:UE)?)\s+L\s*\d+')
def norm(s):return ' '.join(normalize('NFKC',s or '').split())

def classify(x,t,a,b,path,label,h,ctx,quality,node,title):
    outcome,guard=G.references(dict(kind='Dead references',a=a,b=b),t)
    def result(context,detail):return dict(citing_context=context,context_basis=detail,guard_result=outcome+':'+guard)
    def no(detail):return result('unknown',detail)
    if outcome=='drop':return result(dict(sources='unknown',informative='annex',title='title',continuation='continuation')[guard.split(':')[1]],guard)
    path=path or []; meta=[norm(s).lstrip('#* ') for s in [label,h,*(ctx or [])] if s]
    kinds={s.split(':')[0] for s in path}
    if node=='annex' or kinds & {'ann','annex','app','sch','schedule','anx','appendix','bilag'} or any(ANNEX.match(s) for s in meta):return result('annex','location')
    if node in ('recital','preamble') or kinds & {'pre','pr','preamble','rec','recital'} or any(RECITAL.match(s) for s in meta):return result('recital','location')
    if node=='heading' or kinds & {'title','heading','titel'}:return result('title','location')
    if node=='note' or kinds & {'noter','notes','note','sig','fn'} or any(NOTES.match(s) for s in meta):return no('note-or-source')
    if node and node!='provision':return no('tree:'+node)
    if quality!='ok':return no('quality')
    if not path or not any(BODY.match(s) for s in path):return no('no-numbered-body')
    # paragraph with the span, adjacent section heading and start of the article
    para=t[max(0,a-590):b+590];near=norm(para)
    if SAVINGS.search(near) or G.CONT.search(near):return result('continuation','savings')
    if any(TRANS.search(s) for s in meta) or TRANS.search(near) or HISTORY.search(near) or TRANS.search(norm(t[:105])):return result('transitional','time-or-history')
    # Supplement the short guard for multi-line notes.
    line=t[t.rfind('\n',0,a)+1:t.find('\n',b) if '\n' in t[b:] else b+260].lstrip()
    if line.startswith('#') or (h and norm(t[a:b]) in norm(h) and norm(t[:b]) in norm(h)):return result('title','heading')
    if G.NOTE.search(near):return result('annex','informative')
    if G.SOURCES.search(para) or NOTES.match(line) or re.search(r'(?m)^\s*(?:\[\^\d+\]:|(?:fußnote|footnotes?|przypisy|poznámky|allikad|notes?)\b\s*[:\n])',para[:min(a,590)],re.I):return no('source-list')
    if FOOT.match(norm(line[:250])) and JOURNAL.search(line[:540]):return no('source-note')
    if re.search(r'(?i)\b(?:transposes?\s+(?:the\s+)?(?:provisions\s+of|directive)|zur umsetzung (?:der|folgender) richtlinie|transposition des directives|dokonuje\s+się\s+transpozycji|wdraża\w*\s+(?:następujące )?dyrektyw|provádí\s+tyto\s+předpisy|zpracovává\s+příslušné\s+předpisy|ülevõtmine|implementation of (?:eu|council) directives)\b',near):return no('implementation-note')
    if RECITAL.match(line) or RECITAL.match(t.lstrip()[:100]):return result('recital','intro')
    if ANNEX.match(line) or ANNEX.match(t.lstrip()[:100]):return result('annex','intro')
    if re.search(r"(?i)\b(?:repealing|amending|zur änderung|zur aufhebung|tot wijziging van|tot intrekking van|abrogeant|modifiant|deroga(?:n)?|zmieniając\w*|uchylając\w*|que revoga|che abroga|kehtetuks tunnistamise kohta)\s+(?:les? |la |der |die |den |des |il |i |lo |el |las |los |the |de |het |a |o )?$",norm(t[max(0,a-95):a])+' '):return no('embedded-title-or-amendment')
    if len(re.findall(r'\b[^\W\d_]{2,}\b',near.replace(norm(t[a:b]),'')))<3:return no('sparse')
    veto=supplementary(x,title,t,a,b,meta)
    if veto:return result(*veto)
    return result('operative','numbered-body'+('+tree' if node else ''))
