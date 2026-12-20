# nk-ref-repealed: a living provision cites a national act that the register records as repealed.
# Rule RR1 (dated): the citing act was enacted after the cited act's repeal date (drafted against dead law).
# Rule RR2 (stale): the cited act was repealed after the citing act was made, and the citation was never updated.
# Rule: a reference to a repealed act is a real error even when a general redirect clause saves it.
# Excluded: the citing act is not in force; preambles; amending/repealing/transitional/saving/redirect contexts;
# amending acts; self-citations; register matches below 0.95 confidence.
import duckdb, json, re, sys, hashlib, os
OUT='/data/lint/work/flagging/newkinds/refrep'
os.makedirs(OUT, exist_ok=True)
HIST = re.compile(r"(?i)revog|repeal|revok|rescind|\bformer|previous|anterior|dosavadn|zrušen|zrušuj|pozbýv|ve znění účinném|přechodn|abrog|\bancien|transitoire|transit[oó]ri|transitional|saving|ingetrokken|vervallen|zoals (?:die|dat|deze) (?:wet )?luidde|overgang|ophæv|tidligere|herroep|preceding|predecessor|substitut|replaced|nahrazen|remplac|vervangen|continue[sd]? to (?:apply|have effect)|mant[eé]m-se|continua[m]? a aplicar|deemed|construed|read as|ao abrigo d[ao] (?:antig|revog)|derogad|derog|udgået|aufgehoben|außer kraft|established under|made under|granted under|issued under|appointed under|registered under|constituted under|purport|in force (?:immediately )?before|prior to|vydan[éáý] podle|podle dosavadních|acts referred to|enactments referred to|cease to apply|continues? in force so long|shall then expire|cessa(?:m)? de vigorar")
AMEND = re.compile(r"(?i)\b(?:is|are) (?:hereby )?amended|é alterad|são alterad|é aditad|s[aã]o aditad|se mění|se doplňuj|se ruší|est modifi|sont modifi|est compl[eé]t|wordt gewijzigd|worden gewijzigd|komt te luiden|vervalt|\binsert|vkládá|nahrazuj|é revogad|s[aã]o revogad|ändert|geändert|redacç[aã]o|redaç[aã]o|passa a ter a seguinte|passam a ter a seguinte|altera[çc][aã]o ao|aditamento")
AMEND_TITLE = re.compile(r"(?i)\bamendment\b|\bamending\b|que altera|kterým se mění|kterým se zrušuj|modifiant|portant modification|tot wijziging|wijziging van|\(amendment\)|repeal|o zrušení|zrušují|revoga|altera[çc][aã]o|altera o|alterando")
LISTPAT = re.compile(r"(?i)(?:zákon[a-zů]*|nařízení|vyhláš[a-zy]*|loi|décret|ordonnance|wet|besluit|lei|decreto[- ]lei|decreto|portaria|act|regulations?)\s+(?:č\.|n°|nº|n\.º|no\.?)?\s*\d+[/-]\d+")
def key(*a): return 'nk-rr:'+hashlib.sha1('|'.join(map(str,a)).encode()).hexdigest()[:24]
def run(cc):
    b=f"/data/lint/index/{cc}"
    if not os.path.exists(b+'/status.parquet'): return 0
    c=duckdb.connect(); c.sql("set threads=4")
    acols=set(c.sql(f"select * from read_parquet('{b}/acts.parquet') limit 0").columns)
    lang = "a.language" if 'language' in acols else "null"
    rows=c.sql(f"""
    with t as (select act_id, in_force_to rep, confidence, match from read_parquet('{b}/status.parquet') where status='repealed'),
    s as (select act_id, status from read_parquet('{b}/status.parquet')),
    ci0 as (select ci.cit_id, ci.src_prov_id, ci.start, ci."end", ci.raw,
              case when '{cc}'='cz' and ci.target_act_id not like 'sb/%' and regexp_matches(ci.target_act_id,'^[a-z]+/[0-9]{{4}}/[0-9]+$') and regexp_matches(ci.raw,'Sb\\.') and not regexp_matches(ci.raw,'m\\.\\s*s\\.')
                   then 'sb/'||split_part(ci.target_act_id,'/',2)||'/'||split_part(ci.target_act_id,'/',3) else ci.target_act_id end target_act_id,
              ci.target_prov_id, split_part(ci.src_prov_id,'#',1) sa from read_parquet('{b}/citations.parquet') ci where resolution='resolved'),
    ci as (select * from ci0 where target_act_id in (select act_id from t))
    select ci.*, t.rep, t.confidence, t.match, a.title stitle, a.date_enacted sdate, a.year syear, {lang} lang, ta.title ttitle, ta.date_enacted tdate, a.official_url, a.kind skind, p.text
    from ci join t on t.act_id=ci.target_act_id join s on s.act_id=ci.sa and s.status='in-force'
    left join read_parquet('{b}/acts.parquet') a on a.act_id=ci.sa
    left join read_parquet('{b}/acts.parquet') ta on ta.act_id=ci.target_act_id
    join read_parquet('{b}/provisions.parquet') p on p.prov_id=ci.src_prov_id
    where ci.sa<>ci.target_act_id
    """).fetchall()
    cols=['cit_id','prov','start','end','raw','tact','tprov','act','rep','conf','match','stitle','sdate','syear','lang','ttitle','tdate','url','skind','text']
    n=0; stats={'kind_other':0,'series':0,'list':0,'cand':0,'pre':0,'conf':0,'hist':0,'amend':0,'atitle':0,'kept':0,'RR1':0,'RR2':0}
    seen=set()
    with open(f'{OUT}/{cc}.jsonl','w') as f:
        for r in rows:
            x=dict(zip(cols,r)); stats['cand']+=1
            p=x['prov']; frag=p.split('#',1)[1] if '#' in p else ''
            if frag.startswith('pre') or 'intro' in frag or frag in ('title','sig','note'): stats['pre']+=1; continue
            if x['skind']=='other': stats['kind_other']+=1; continue
            if (x['match']!='exact') and (x['conf'] or 0)<0.95: stats['conf']+=1; continue
            t=x['text'] or ''; a=max(0,(x['start'] or 0)-180); w=t[a:(x['end'] or 0)+180]
            if HIST.search(w): stats['hist']+=1; continue
            if cc=='cz' and x['tact'].startswith('sbms/') and not re.search(r'(?i)m\.\s*s\.|mezinárodn',x['raw']+w[150:260]): stats['series']+=1; continue
            if len(LISTPAT.findall(w))>=3: stats['list']+=1; continue
            if re.search(r'(?i)ve znění[^.;]{0,40}$|na reda[cç][aã]o d[aeo][^.;]{0,30}$|as amended by[^.;]{0,30}$',t[max(0,(x['start'] or 0)-70):(x['start'] or 0)]): stats['list']+=1; continue
            if AMEND.search(t[max(0,(x['start'] or 0)-400):(x['end'] or 0)+100]): stats['amend']+=1; continue
            if AMEND_TITLE.search(x['stitle'] or ''): stats['atitle']+=1; continue
            dk=(p,x['tact'])
            if dk in seen: continue
            seen.add(dk)
            rep=str(x['rep'] or '')
            if rep[:4]>'2026': rep=''
            sd=str(x['sdate'] or '') or (str(x['syear']) if x['syear'] else '')
            if not sd:
                m=re.search(r'/((?:18|19|20)\d\d)/',x['act'] or '');  sd=m.group(1) if m else ''
            rule='RR1' if (rep and sd and (sd[:10]>rep[:10] if len(sd)>=10 else sd[:4]>rep[:4])) else 'RR2'
            stats[rule]+=1; stats['kept']+=1
            why=(f"cites {x['ttitle'] or x['tact']}"[:200]+f", which the register records as repealed{(' on '+rep[:10]) if rep else ''}"
                 +(f"; the citing act dates from {sd[:10]}, after the repeal" if rule=='RR1' else "")+(" (in a footnote)" if '<sup>' in w[:200] else "")+". Is the reference to the repealed act still in the text in force (a redirect clause does not cure it)?")
            f.write(json.dumps(dict(key=key(cc,p,x['start'],x['tact']),cc=cc,level=None,lang=x['lang'],act=x['act'],prov=p,kind='Reference to a repealed act',
                words=x['raw'],url=x['url'],why=why,status='flag',detector='nk-ref-repealed',version='0.1',rule=rule,target_act=x['tact'],
                target_repealed=rep[:10] or None,citing_enacted=sd[:10] or None,a=x['start'],b=x['end'],window=w[:520]),ensure_ascii=False)+'\n')
    print(cc,stats,flush=True)
    return stats['kept']
if __name__=='__main__':
    tot=0
    for cc in sys.argv[1:]: tot+=run(cc) or 0
    print('total',tot)
