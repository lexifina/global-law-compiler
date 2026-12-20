import re
exclude=re.compile('pajak|cukai|fiskal|retribusi|bea |anggaran|keuangan|pendapatan|tarif|perubahan|mengubah|diubah|perpajakan|pungutan|apbd|apbn|perbendaharaan|belanja|dana |subsidi|pembiayaan',re.I)
label=re.compile(r'(?m)^\s*\(([1-9]\d?)\)\s+(?=[A-Z])')
ref=re.compile(r'\bsebagaimana dimaksud pada ayat \(([1-9]\d?)\)')
def detect(t):
 if exclude.search(t) or t.count('Pasal ')>6:return
 ls=list(label.finditer(t))
 if len(ls)<2 or [int(m[1]) for m in ls]!=list(range(1,len(ls)+1)):return
 for i,m in enumerate(ls):
  if not i:continue
  clause=t[m.start():ls[i+1].start() if i+1<len(ls) else len(t)].strip()
  r=ref.search(clause)
  if r and r[1]==m[1] and 9<=r.start()<120 and 20<=len(clause)<=520 and clause.endswith('.') and len(re.findall(r'\bayat\b',clause,re.I))==1 and not re.search('(?i)pasal|huruf|angka |dan/atau|lampiran|[:;]|[. ]\\. |\\n\\(',clause) and not re.search(r'\d|[.]',clause[4:r.start()]):
   yield clause
