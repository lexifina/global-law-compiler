import re,hashlib,json,gzip,collections
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
words={
'kr':'''신청 신청서 승인 제출 지정 취소 확인 등록 신고 허가 동의 통지 변경 설치 시행 지원 운영 관리 조례 규칙 조항 규정 법령 조치 위반 처리 업무 사무 사업 계획 사업자 대상 대상자 범위 방법 절차 기준 기관 관계 관련 사항 내용 의견 적용 결정 심사 심의 평가 조사 검사 교육 보호 안전 시설 이용 제공 필요 공고 지역 주민 시민 서비스 보건 건강 문화 복지 환경 보전 건설 도로 도시 주택 교통 주차 재난 예방 피해 계획 구역 행정 장관 시장 군수 구청장 도지사 특별시장 교육감 지방자치단체 대통령령 조례안 공무원 보고 이행 책임 의무 권리 제한 자료 서류 기간 소속 대표자 소유자 이해관계인 발전 활성화 조성 촉진 개선 증진 육성 공공 정책 각호 각목 목적 효율적 종합적 체계적''',
'jp':'''申請 申請書 承認 提出 指定 取消 確認 登録 届出 許可 同意 通知 変更 設置 施行 支援 運営 管理 条例 規則 条項 規定 法律 法令 措置 違反 処理 業務 事務 事業 計画 事業者 対象 対象者 範囲 方法 手続 基準 機関 関係 関連 事項 内容 意見 適用 決定 審査 審議 評価 調査 検査 教育 保護 安全 施設 利用 提供 必要 公告 地域 住民 市民 保健 健康 文化 福祉 環境 保全 建設 道路 都市 住宅 交通 災害 予防 被害 区域 行政 大臣 市長 町長 村長 知事 市町村 都道府県 地方公共団体 政令 報告 責任 義務 権利 制限 資料 書類 期間 代表者 所有者 促進 改善 増進 育成 公共 政策 各号 前項 前条 次条 同条 本条 別表 目的 自動車 建築物''',
'tw':'''核准 許可 提出 指定 撤銷 確認 登記 通知 變更 設置 施行 支援 營運 管理 條例 規則 法律 法令 措施 違反 處理 業務 事務 事業 計畫 對象 範圍 方法 程序 標準 機關 關係 相關 事項 內容 意見 適用 決定 審查 評估 調查 檢查 教育 保護 安全 設施 使用 提供 必要 公告 地區 居民 服務 衛生 健康 文化 福利 環境 建設 道路 都市 住宅 交通 災害 預防 區域 行政 市政府 政府 報告 責任 義務 權利 限制 資料 文件 期間 所有人 促進 改善 公共 政策 各款 前項 前條 本條 本法 目的 人員 單位 作業 設備 建築物 主管 中央 地方 名稱 證明'''}
D={cc:{w+s+w:w for w in ws.split() for s in (['',' '] if cc=='kr' else [''])} for cc,ws in words.items()}
right={'jp':r'(?:する|した|され|に|を|が|の|は|で|と|から|まで|及び|又は|。)','tw':r'(?:。|，|申請|應|之|及|者|為|得|於)','kr':r'(?:[의이가를을은는에와과도](?=\s|[,.])|에서 |으로 |하는 |한다\.|하되,|하여 |하고 |한다며 )'}
def selected(t,cc):
 for z,w in D[cc].items():
  if t.count(z)!=1:continue
  a=t.index(z);b=a+len(z)
  if not re.match(right[cc],t[b:]):continue
  if cc=='kr':
   if w in ('시장','지역','동의','도로','조례','구역','시민','주민','주택'):continue
   if ' ' in z and re.search('[가-힣]$',t[:a]):continue
   if t[:a].endswith(('바','시','국')):continue
  if cc=='jp' and w in ('各号','前項','前条','次条','同条','本条','別表'):continue
  if cc=='tw' and w in ('前項','前條','本條','本法','各款'):continue
  if re.search(r'[|\t]',t[max(0,a-20):b+20]):continue
  yield a,b,z
if __name__=='__main__':
 hits=[];seen=collections.Counter()
 for u,h,act,i,t in map(json.loads,gzip.open('sel.gz')):
  seen[u]+=1
  for a,b,z in selected(t,u[:2]):hits.append([u,h,act,i,sha(t),a,b,z])
 units={u:int(n) for u,_,n in map(str.split,open('export.log'))};assert seen==collections.Counter(units)
 hits.sort();print(sum(seen.values()),len(hits));json.dump(hits,open('hits.json','w'),ensure_ascii=False)
