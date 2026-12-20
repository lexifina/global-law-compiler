# Selected lexical probes from ../formal-bulk/forest.py 2026-12-16 UTC
import re
dead=re.compile(r'(?i)^\s*[\[(. ]*(?:repealed|omitted|revoked|abrogé|abrogato|revogado|derogado|aufgehoben|uchylony)[ .\])]*\s*$')
ref=re.compile(r'(?i)\b(section|article|artículo|artigo|articolo|paragraphe?)\s+([1-9][0-9]{0,5})\s+(of this (?:act|law|regulation|code)|de la présente (?:loi|ordonnance)|du présent (?:code|règlement)|de esta ley|desta lei|della presente legge)\b')
iso=re.compile(r'(?<![\w/-])((?:1[6-9]|20|21)\d\d)-(\d\d)-(\d\d)(?![\w/-])')
quantity=re.compile(r'(?i)\b(within|at least|less than|more than|not exceeding|no more than|not less than|up to|pendant|dans les|w ciągu|dentro de)\s*\Z')
duty=re.compile(r'(?im)(?:^|[.;:]\s+|\)\s+)((?:the |a |an )?[a-z][a-z -]{1,45}?) (shall|must) ([a-z][a-z -]{2,90}?) within ([1-9][0-9]{0,3}) (days?|hours?|months?) ((?:after|of|from) [a-z -]{4,100})[.;]')
limit=re.compile(r'(?i)\b(?:is|are|be|of) (at least|more than|not less than|not fewer than) ([0-9]{1,7}) and (at most|less than|not more than|not exceeding|no more than) ([0-9]{1,7})\b(?![.,]\d)')
exclude=re.compile(r'(?i)\b(?:from|between) (\d{1,5}) (?:to|and) (\d{1,5}) (days|years|units|months),? except (?:from|between) (\d{1,5}) (?:to|and) (\d{1,5}) \3\b')
pp=re.compile(r'(?m)^\s{0,3}((?:\d{1,3}\s?% *\+ *){1,12}\d{1,3}\s?%) *= *(\d{1,3})\s?%[. ]*$')
expr=re.compile(r'(?m)^[ \t]{0,6}((?:\d{1,6} *\+ *){1,12}\d{1,6}) *= *(\d{1,7})[. ]*$')
