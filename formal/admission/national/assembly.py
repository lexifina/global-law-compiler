"""Extra precision filter. No release for adjacent rows or a failed scope check."""
from retake import *
exc=re.compile('조세|관세|세목|원천징수|세액|소득세|법인세|세무|지방세|부가세|징수|세입|세관|세제|양도세|가산세|성명|생년|서명|이름|개인정보|거주지|주민등록|주소|수사|병기|국방|총포|사망|총기|처방|의약|감염|질병|원자력|별지|별표|인증서|국군|군인|총리|번지|개정문|각료|관보|氏|署名|大臣|総理|様|番地|住所|生年|個人情報|記名|戸籍|法務局|犯罪|刑事|死亡|罰金|火薬|兵器|自衛隊|放射|国防|医薬|医療|庁長官|法令番号|法案提出|附則|勅令|公示送達')
extras=re.compile(r"[A-Za-z]{3,}|https?:|@|[一-龥]{15,}")

def screened(cc):
 assert cc in ('jp','kr')
 ords=sorted(i['ordinal'] for i in dataset(cc)[2]['rows'] if 'multi'in i['bits'] and 'weighted'in i['bits']);assert 1<=len(ords)<=20
 out=packets(cc,ords)
 for i,u in out.items():
  t=u['text'];title=u['source']['title']
  if exc.search(t+' '+title) or extras.search(t+' '+title) or len(t)>1700 or len(title)>65:print(i,'skip');continue
  m=weight.search(t);print(i,title,len(t),t[max(m.start()-22,0):m.end()+33].replace('\n',' '))
if __name__=='__main__':screened(sys.argv[1])
