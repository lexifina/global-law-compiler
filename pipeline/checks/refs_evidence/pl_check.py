"""Cross-check contrary chronology without using the detector's status or dates."""
from verify import *
def check_pl():
    d=T.db();state=setup('national','pl');base=state[0];idx=T.folder('national','pl')
    d.sql("""create temp table contrary as select v.*,p.act,p.prov,p.pos,p.mark,c.cite,c.hint from 'validation.parquet' v
        join 'pin.parquet' p using(key) left join 'coords.parquet' c using(key) where v.cohort='copy' and v.date_test='end-not-earlier' and v.date_basis='PL:stan-na'""")
    n,acts,provs,targs=d.sql('select count(*),count(distinct act),count(distinct (act,prov)),count(distinct cited) from contrary').fetchall()[0]
    assert n==d.sql("select count(*) from 'validation.parquet' where cohort='copy' and date_test='end-not-earlier'").fetchall()[0][0]
    print('spans acts provisions targets',n,acts,provs,targs)
    register=d.sql(f"select status,match,source,count(*) from '{idx}/status.parquet' where act_id in (select act from contrary) group by all").fetchall()
    print('act-level status, not text date:',register)
    seen=set();groups=Counter();audit=Counter();checks=Counter();readmes={};receipts={}
    for x in T.rows(d.execute(f"""select c.*,p.text,p.file,p.line_start,p.line_end from contrary c join '{idx}/provisions.parquet' p on p.act_id=c.act and p.prov_id=c.prov""")):
        assert x['unit']==x['cc']=='pl' and x['part']=='national' and x['tree']=='provision' and x['register']=='EU CELLAR'
        act=x['act'];c=x['cited'];key=x['key'];a,b=x['a'],x['b'];t=x['text'];ref=t[a:b];assert key not in seen;seen.add(key)
        if x['pos']:
            h=hashlib.blake2b(digest_size=16)
            for name in ('cc','level','lang','act','prov'):h.update((x[name] or '').encode()+b'\0')
            h.update(t.encode());assert x['pos']==f'{h.hexdigest()}:{a}:{b}' and x['mark']=='e:'+c;audit['coordinate']+=1
        else:
            assert ref==x['cite'];lo=t.rfind('\n',0,a)+1;line=t[lo:].split('\n',1)[0]
            if len(line)>300:
                i=max(a-150,lo);line=t[i:i+300]
            assert any(hashlib.sha256(s.encode()).hexdigest()==x['hint'] for s in (line,line.strip()));audit['legacy']+=1
        nums=[int(v) for v in re.findall('[0-9]+',ref)];year,num=int(c[1:5]),int(c[-4:]);assert c in ref or (num in nums and (year in nums or year%100 in nums))
        assert ast(state,x['file'],t,a,b,x['line_start'],x['line_end'])=='provision'
        assert G.references({'kind':'Dead references','a':a,'b':b},t)==('keep','clear')
        if act not in readmes:
            path=localfile(base,act+'/README.md');s=path.read_text()
            url='https://api.sejm.gov.pl/eli/acts/DU/'+act.split('/',1)[1];assert '<'+url+'>' in s
            pub_id,pub_day,asof=re.findall(r'Tekst jednolity: Dz.U. (\d{4} poz. \d+) \(([0-9-]+)\), stan na ([0-9-]+)\.',s)[0]
            readmes[act]=(url,pub_id,pub_day,asof,digest(path))
        url,pub_id,pub_day,asof,sha=readmes[act];assert asof==str(x['citing_date']) and asof<=pub_day
        if c not in receipts:
            f=LIVE/(x['proof']+'.csv');assert digest(f)==x['proof']
            rows=[r for r in csv.DictReader(f.open()) if r['c']==c];assert rows and all(r['f']=='0' and r['eov'] for r in rows)
            ends={r['eov'] for r in rows};receipts[c]=(min(ends),max(ends))
        first,last=receipts[c];assert last==str(x['end_date']) and last>asof and not x['eligible']
        for name,yes in [('first_after_asof',first>asof),('last_after_asof',last>asof),('first_after_both',first>pub_day),('last_after_both',last>pub_day)]:checks[name]+=int(yes)
        groups[(act,url,pub_id,pub_day,asof,sha,c,first,last,x['proof'],first>asof,last>asof,first>pub_day,last>pub_day)]+=1
    assert n==len(seen) and len(readmes)==acts and len(receipts)==targs
    print('checked',len(seen),audit,checks,'groups',len(groups))
    with open('PL-DATES.new','w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('act eli unified_DzU publication asof readme_sha256 celex first_end last_end receipt_sha256 first_after_asof last_after_asof first_after_both last_after_both copies'.split())
        for key,count in sorted(groups.items()):w.writerow((*key,count))
    os.replace('PL-DATES.new','PL-DATES.tsv')
if __name__=='__main__':check_pl()
