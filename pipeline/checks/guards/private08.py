# Reject whole passages before masking. Never send a list, case, address or appointment.
import regex as rx
patt=rx.compile(r'''(?ix)\b(?:list[eoa]?\s+(?:de[sl]?\s+|of\s+)?(?:nom|names?|person|b[ée]n[ée]fic|candidat|admi|elect|civil|retraite|passager|liste|adjudic)\w*|roster|prenom\w*|d[ée]c[ée]d\w*|fils|matricul\w*|surname|born|birth\w*|petitioner|candidate|named|deceased|appoin\w*|resid\w*\s+at|nationali[tz]\w*|regist[r]?ed\s+office|identit\w*|licensee|defendant|plaintiff|donor|president|minister|ministre|ma[iî]tre|counsel|to\s+be\s+\w+\s+of|signatory|signature|family|citizen|widow|d[ée]sign[ée]\w*|domicil\w*|madame|monsieur|mademoiselle|mr|mrs|ms|mme|mlle|mm|sr|sra|srta|se[nñ]or\w*|d[on]n|tia|dr|prof|individu\w*|nomm\w*|titular\w*|nasc[iu]\w*|pensi[óo]n\w*|retraite|beneficia\w*|candidat\w*|poblador\w*|nombres?|apellidos?|nombre\s+del|n[ée]e?s?\s+(?:le|en|à)|particulier\w*|heredero\w*|demandeur|notaire|privad\w*|b[ée]n[ée]fic\w*|adjudic\w*|c[ée]dula|nacionali\w*|hrsg|verleihung|verleih\w*|wohnhaft|geboren|adress\w*|ind[ií]vi\w*|heren|melde\w*|\w*passport\w*|cpf|dni|telefon\w*|t[ée]l[ée]phon\w*|expedient\w*|citoyen\w*|judic\w*|assignee|sponsor|grant\s+to|names?|court|tribunal|fisc\w*|tax\w*|incometax|steuer\w*|impuest\w*|tribut\w*|impost\w*|imp[ôo]t\w*|vergi|belasting|admissi\w*|allocation\s+de|homolog\w*)\b|@[a-z]|\d{5}|(?:\d[ /\-.:]?){9}|https?://''')
cap=rx.compile(r'(?<!\p{L})[\p{Lu}\p{Lt}][\p{L}\p{M}-]*|□')
listing=rx.compile(r'(?:§[\s.,;:–/\d\-…\[\]{}<>↵()]*(?:(?:d[aeiou]|l|du|de[srl]?|la|le|van|von|el|da|dos|y|et|and|di|of|a)\b\W{1,4})?){3}|(?:§\s+§\s*[,;])|(?:§\s*[,;:]\s*§)')
script=rx.compile(r'[^\p{Latin}\p{M}\p{N}\p{Z}\p{P}\p{S}\s\x00-\x7f]')
def roster(s):
 if patt.search(s) or script.search(s):return True
 v=cap.sub('§',s)
 return bool(listing.search(v) or rx.search(r'(?:\b[\p{Lu}][.]\s*){2}',s) or rx.search(r'\b\p{Lu}\p{Ll}{2,}\s+\p{Lu}\p{Ll}{2,}',s) or rx.search(r'[,;][\s\d.]+§\W{1,6}§|(?:§\W{1,3}){2}.{0,18}§',v))
def hide(s):
 # No original uppercase token, including singletons and split OCR. Preserve punctuation; remove mixed letter-digit tokens.
 s=rx.sub(r'[\p{L}\p{M}\p{N}_]+',lambda m:'□' if (m[0].lower()!=m[0] or rx.search(r'\d',m[0]) and rx.search(r'\p{L}',m[0])) else m[0],s)
 return ' '.join(s.split())
