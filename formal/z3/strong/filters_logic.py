# Selected lexical probes from ../detect/modules/logic.py 2026-12-16 UTC
import re
nums='one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split()
num=r'(?:[0-9]{1,3}|'+r'|'.join(nums)+r')'
def nval(x):return int(x) if x.isdigit() else 1+nums.index(x.lower())
size=re.compile(r'\b(?:shall (?:consist of|comprise|be composed of)|consists of|comprised of|compos[ée]e? de|compuest[oa] (?:de|por)|compost[oa] (?:de|por)) ('+num+r') (?:members|membres|miembros|membros)\b',re.I)
quorum=re.compile(r'\bqu[oó]rum (?:of |for (?:a |any )?meeting(?:s)? )?(?:(?:shall be|is|est de|es de|será de|é de) )?(?:at least )?('+num+r')\b(?![%/0-9]|[.,]\d| (?:per|por|pour|percent|in|out)\b)',re.I)
pen=r'(?:imprisonment|emprisonnement|prison|prisión|prisão|reclus(?:ión|ão|ione)|detenção|freiheitsstrafe|închisoare|лишения свободы)'
year=r'(?:years?|months?|days?|ans?|mois|jours?|años?|meses|días?|anos?|dias?|anni|mesi|jahren?|monaten?|ani|luni|лет|года|месяцев)'
prison=re.compile(pen+r' (?:for (?:a term of )?|de |d[e’\']|von |da |от |la )?(?:not less than |at least |au moins |from |entre |de |от )?(\d{1,3})(?: ('+year+r'))? (?:to|(?:and |but )(?:not more than|not exceeding)|à|a|até|bis(?: zu)?|la|до|y|e|et) (\d{1,3}) ('+year+r')\b',re.I)
amend=re.compile(r'\b(?:substitut|replac|chang|amend|redu[cz]|remplac|modifi|sustitu|substitu|pass[ea]|alterad|supprim|aument|instead|decrease|increas|lowered|raised|convert|замен|ersetz|înlocui)',re.I)
below=r'less than|under|fewer than|moins de|menos de|menys de|менее|меньше'
above=r'more than|over|plus de|más de|més de|mais de|свыше|более'
axis=r'(?:employees|workers|members|persons|inhabitants|voters|residents|habitants|salariés|habitantes|trabajadores|assalariats|treballadors|empregados|человек[а]?|граждан)'
lo=re.compile(r'\b(?:('+below+r') |(\d{1,7}) (?:to|à|a|até|до) )(\d{1,7}) ('+axis+r')\b',re.I)
hi=re.compile(r'\b(?:'+above+r') (\d{1,7}) ('+axis+r')\b',re.I)
lim=r'(?:years|months|days|ans|mois|jours|años|meses|días|anos|dias)'
interval=re.compile(r'\b(at least|more than|over|older than|au moins|plus de|al menos|más de|pelo menos|mais de) (\d{1,5})(?: ('+lim+r'))? (?:and|but|et|mais|y|pero|e|mas) (less than|at most|younger than|moins de|menos de) (\d{1,5}) ('+lim+r')\b',re.I)
quant=r'(?:at least|no fewer than|au moins|al menos)'
exclude=re.compile(r'\b(?:if|when|si) ([\w ]{3,55}?) '+quant+r' (\d{1,6}) ([a-zÀ-ž]{3,22})[,;.]? [^.!?;]{0,125}?\b(?:unless|except (?:if|when)|sauf si|salvo si) \1 '+quant+r' (\d{1,6}) \3\b(?=\s{0,3}[.;]|$)',re.I)
duty=re.compile(r'(?:^|[.?!;]\s{1,4}|\b\d{1,3}[)]\s{1,4})((?:the|a|an|each|every) [a-z -]{3,48}?) (shall|must) (not )?([a-z][a-z -]{7,86})(?=[.;]|$)',re.I)
qual=re.compile(r'\b(?:subject|only|unless|if|where|when|otherwise|except|until|before|after|despite|or|without|either)\b',re.I)
term=r'[a-zÀ-ž][a-zÀ-ž -]{1,55}'
definition=re.compile(r'[“‘«"\']('+term+r')[”’»"\'] (?:means|signifie|significa) (?:the |le |la |el |o )?[“‘«"\']?('+term+r')[”’»"\']?(?=[.;]|$)',re.I)
