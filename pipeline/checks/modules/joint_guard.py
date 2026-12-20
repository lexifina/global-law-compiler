"""Secondary review exclusions. Apply before ranking. Extends metatitle gate. Not a clearance."""
import re, json,functools
from pathlib import Path
more=re.compile(r'(?i)税|贈与|保険料率|租税|徴税|口座振替|徴収|재산세|소득세|납세|الجباية|الضرائب|الضريبة|الجبائي|قانون المالية|(?:^|[\W_])(?:finances|loi.de.finances|recouvrement|orçamento do estado|tarif|impôt|taxe|taxa|fiscal|tribut|tasse|estate duty|contribuição fiscal|taxation|income tax|local taxes|steuer|customs|individual petition|name change|naturalization|nomination|impuesto|tassa|dogana|excise|levy|tax\b|taxes\b|imposta|personal relief|budget|dotation|denaturalization)')
ptskip=re.compile(r'(?i)orçamento|fisc[a-z]|tribut|impost[o]|tax[a]|contribuiç|alfândeg|finanç|aduaneir|nomea|aposentad|selo|\bIVA\b|IRC\b|IRS\b|benef[ií]cio fiscal|nomeação|condecora|pensão|medalha|designa\s+[oa]\b')
bad=re.compile(r'(?i)fisc|tass[ae]\b|impost|steuer|douan|belasting|tax(?:e|a|ation|able|\b)|catast|impôt|dogan|tribut|增值|稅|関税|ris.bka|[a-z]lii\.|leychile|bcn\.cl|\.lii\.|loi.{0,15}finances|d[eé]cret.{0,18}finances|private|personal|nationalité|nominations?|individuel|mariage|naissance|nommé|nomina di|concession de|naturaliza|naturalisa|single applicant|expropri|citizenship|licence to|CPF|\*\*\*\.|\b\d{3}\.\d{3}\.\d{3}-\d\d|\bnasciment|\b(?:RG|DNI|NIF|CURP)\b|matrícula|servidor[a]?\b|\b(?:telephone|email|fax|beneficiár|particulier)\b|[a-z\d]@[\w.]|Nomea|Pessoal|aposentad|funcion[aá]rio|conced[oe]r? a|homenage|mérito|pens[ãa]o')
@functools.lru_cache(20000)
def pt(act):
 root=Path('/data/lint/corpora/portugal-law');p=(root/act/'record.json').resolve()
 if not p.is_relative_to(root) or not p.is_file():return 'PT no record'
 x=json.loads(p.read_text());s=(x.get('title') or '')+' '+(x.get('summary') or '')
 if not s.strip() or ptskip.search(s) or more.search(s) or bad.search(s):return 'PT stop'
 return ''
def reject(d):
 t=d['title'] or '';s=' '.join(d.get(k,'') or '' for k in ('title','act','url','evidence'))
 if not t.strip():return 'no title'
 if d['unit']=='us-ok-local' or d['cc']=='br' and d['k']=='blank':return 'mixed sources'
 if more.search(s) or bad.search(s):return 'secondary'
 if d['cc']=='pt':return pt(d['act'])
 return ''
