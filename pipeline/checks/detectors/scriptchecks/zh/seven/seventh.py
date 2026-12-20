from extra import *
# Diagnose malformed labels in explicit native references, isolated numeral-year slips,
# repeated predicate markers, punctuation across width boundaries and deleted paragraphs.
ref7=re.compile(rf'第\s*({N}{{1,7}})\s*([條条款項项節节章])')
y7=re.compile(rf'(?<![\d{D}{U}])([{D}0-9０-９]{{3,5}})年({N}{{1,3}})月({N}{{1,3}})日')
d7=re.compile(r'([不得免须須依可应應是為为之其在經经且以將将有及於于由按照向仍自所])[ \u3000]*\1')
p7=re.compile(r'(?<=[一-鿿])(?:[,，、]{2}|[。；;！？][。，；;、]|[，、][；;：:。]|[：:]{2})(?=[一-鿿])')
r7=re.compile(rf'本[條条]第({N}{{1,4}})[款項项]');l7=re.compile(rf'(?:^|[：:。；\n])\s*[（(]({N}{{1,4}})[）)]\s*(刪除|删除|廢止|废止)?')
def seven(t,c,cnt):
 if correction.search(t.replace('删除','').replace('刪除','')):return
 if '第' in t:
  for m in ref7.finditer(t):
   cnt['ref7']+=1;v=number(m[1])
   if v is None or not v or re.search('十十|百百|千千|零零|零十|百十百',m[1]):yield 'mal',m
 if '月' in t and '日' in t:
  for m in y7.finditer(t):
   y,h,d=map(number,m.groups());cnt['y7']+=1
   if not y or not h or not d or h>12 or d>31:continue
   if len(m[1])==5 or len(m[1])==3 and y>200 and c!='tw' or len(m[1])==4 and not 1500<=y<=2150:yield 'year',m
 for m in d7.finditer(t):
  if not m.start() or m.end()==len(t):continue
  pre=t[m.start()-1];post=t[m.end()];w=m[1]
  if w+post in ['不得','得到','以下','以上','以前','以及','所在','所有','由於','由于','其餘','其他','其余','有關','有关','依照','依法','依據','依据','可以','是否','仍然','自行','之日','之日起','所需','所谓','所謂','之間','之间','其中','本人']:continue
  if pre+w in ['應有','应有','具備','所有','持有','國有','国有','已有','没有','沒有','共有','享有','应当','應當','可以','得以','應以','应以','於其','于其','及其','其他','作為','作为','行為','行为','因為','因为','予以','是以','加以','所以','不得','取得','獲得','获得','應得','应得','人民','自由','在在','依據','依据','涉及','波及','普及','危及','日常','来自','來自','在於','在于','處於','处于','对于','對於','由於','由于','属于','屬於','關於','关于','依照','按照','參照','参照','比照','執照','执照','處所','处所','場所','场所','住所','事所','事務','事务','院所','機所','設所','分所','所所','其所','另有','載有','载有','設有','设有','備有','备有']:continue
  if re.match('[一-鿿，；。：]',pre) and re.match('[一-鿿]',post):yield 'd7',m
 for m in p7.finditer(t):yield 'p7',m
 if ('刪除' in t or '删除' in t) and '本' in t:
  labels=[(number(m[1]),m[2]) for m in l7.finditer(t)]
  if len(labels)>2 and [x for x,y in labels]==list(range(1,len(labels)+1)):
   for m in r7.finditer(t):
    if number(m[1]) in {x for x,y in labels if y}:yield 'del7',m
def narrow(k,m,t):
 if k=='d7' and m[1] in '由之於为為' and not (m[1]=='由' and t[m.start()-1] in '事理緣缘藉原經经') and m[0]==m[1]*2:return 'zh-particle'
 if k=='p7' and m[0] in [',，','，,',',、','、,']:return 'zh-separator'
