"""National treaty printings, not the latest international text or evidence of current parties."""
from .build import pick,span,add,source,register,entry,read
import re

AIR='acts/carriage-by-air-montreal-convention-1999-act'
ROAD='acts/1990/13-international-carriage-of-goods-by-road-act-1990'
EXT='acts/1965/17-extradition-act-1965'
PARIS='statutory-instruments/1966/161-extradition-act-1965-part-ii-no-1-order-1966'
SPAIN='statutory-instruments/1983/10-extradition-act-1965-part-ii-no-17-order-1983'

def cut(d,rx):
    m,=re.finditer(rx,source(d),re.M|re.S)
    return span(d,m)

def sections(d,counts):
    seq=[i for n in counts for i in range(1,n+1)]
    it=list(re.finditer(r'(?im)^Article (\d+)\*?$',source(d)))
    if [int(m[1]) for m in it]!=seq:raise ValueError(d['prov_id'])
    return [span(d,m) for m in re.finditer(r'(?ims)^Article \d+\*?$.*?(?=^Article \d+\*?$|\Z)',source(d))]

def schedule():
    sg=lambda p:pick('sg','en',AIR+'#'+p)
    ie=lambda a,p:pick('ie','en',a+'#'+p)
    air=sg('sch');road=ie(ROAD,'sch:1978');ext=ie(PARIS,'sch')
    montreal=sections(cut(air,r'\A.*?(?=^THE SCHEDULE — continued\n+ADDENDUM)'),[57])
    cmr=sections(road,[51,12]);paris=sections(ext,[32])
    revision=cut(air,r'^ADDENDUM\n.*\Z');review=sg('sec:7')
    assert 'with effect from 28 December 2019' in source(revision)
    assert 'with effect from 30 December 2009' in source(revision)
    assert 'Article 23 of the Convention is amended' in source(cmr[52])
    # Dedicated ids in details; keep actual index keys (several treaty articles in one provision).
    for sec,n in [(2,34),(4,53),(4,56),(5,17),(6,22),(7,21),(7,22),(7,23),(7,24),(8,31),(9,35),(10,50),(11,57)]:
        a=sg('sec:'+str(sec));z='Article 21, 22 or 23 of the Convention' if sec==7 and n!=24 else f'Article {n} of the Convention'
        assert z in source(a)
        yield add(a,montreal[n-1],'schedule_cite','Montreal 1999: '+z+'; scheduled printing; see revision addendum for limits',.99,
            support=[sg('sec:2'),sg('sec:3'),review,revision],article=n,instrument='Montreal 1999',
            reservations='unknown',limit_version='base text plus addendum; later changes unknown')
    for sec,n in [(1,31),(1,34),(1,3),(2,46),(3,22)]:
        a=ie(ROAD,'sec:'+str(sec));z=f'Article {n}'+('(2)' if n==22 else '')+' of CMR'
        assert z in source(a)
        yield add(a,cmr[n-1],'schedule_cite','CMR 1956: '+z+'; s.1 definition incorporates 1978 protocol',.99,
            support=[ie(ROAD,'sec:1'),ie(ROAD,'sec:2')],article=n,instrument='CMR 1956',reservations='unknown')
    yield add(ie(ROAD,'sec:6'),cmr[52],'schedule_topic','CMR Protocol 1978 art.2 amending art.23: unit of account and conversion',.96,
        support=[cmr[22],ie(ROAD,'sec:1'),ie(ROAD,'sec:2')],article=2,instrument='CMR Protocol 1978',reservations='unknown')
    pre=ie(PARIS,'pre');assert 'European Convention on Extradition' in source(pre)
    irish=cut(paris[8],r'^\* The following reservation.*\Z')
    paris[8]=cut(paris[8],r'\A.*?(?=^\* The following reservation)')
    for sec,n,label in [(10,2,'thresholds'),(14,6,'nationals'),(15,8,'pending proceedings'),(17,9,'final judgment'),(18,10,'time bar'),
        (19,11,'capital punishment'),(20,14,'speciality'),(21,15,'third country'),(23,12,'request'),(25,12,'supporting documents'),
        (27,16,'provisional arrest'),(24,17,'concurrent requests'),(34,18,'failure to take over'),(32,19,'postponed surrender')]:
        yield add(ie(EXT,'sec:'+str(sec)),paris[n-1],'schedule_topic',f'ETS 024 art.{n}: {label}; topic only, not applicable regime',.94,
            support=[pre]+([irish] if n==9 else []),article=n,instrument='ETS 024',reservations='unknown')
    yield add(irish,paris[8],'printed_reservation','ETS 024 art.9: Irish reservation note on third state judgment',.98,
        support=[pre],article=9,instrument='ETS 024',participant='ie',current_scope='unknown')
    # Irish SI as transcribed; the index container called art:7 includes schedule material.
    bundle=ie(SPAIN,'art:7');head=cut(bundle,r'^2\. \(Reservations and Declarations .*?^Translation\.')
    assert 'deposited by Spain on 7 May 1982' in source(head)
    for n,u in [(1,'1:'),(10,'10.'),(21,'21.5.'),(23,'23.'),(2,'2.7.'),(3,'3.'),(6,'6.1 (b).'),(9,'9.'),(11,'11.')]:
        k='reservation' if n in (1,10,21,23) else 'declaration'
        prefix=('To' if k=='reservation' else 'Concerning')+' Article '+u
        item=cut(bundle,'^'+re.escape(prefix)+r'\n\n[^\n]+')
        yield add(item,paris[n-1],'printed_'+k,'ETS 024: Spain, '+k+', '+prefix+' as translated in IE SI 10/1983 Schedule Part I',.98,
            '1982-05-07','deposit stated in national printing',[head,ie(SPAIN,'pre'),ie(SPAIN,'art:2'),pre],
            article=n,instrument='ETS 024',participant='es',current_scope='unknown')


def registration():
    for r,l,d in register('un-treaties'):
        k=r['id']
        if k not in ('unts-i-24817','unts-i-30597'):continue
        pdf='intl/corpora/un-treaties/'+r['document'];s=r['document_source']
        assert read(pdf)[1]==r['sha256']
        for v in r['applicability']:
            iso=v['iso_alpha2'];page=v['source_page']
            assert page=={'unts-i-24817':34,'unts-i-30597':203}[k]
            e=entry(d,l,v);e.update(cc=iso.lower(),prov_id=k+'#party:'+iso)
            yield add(d,e,'initial_list',k+' UNTS initial entry only: '+iso,.96,v['in_force_on'],'initial entry into force as printed',
                publication=s['url'],volume_sha=s['source_sha256'],pdf=pdf,pdf_sha=r['sha256'],page_in_volume=page,
                page_in_excerpt=1+page-s['pdf_page_from'],reservations='unknown',succession='unknown',
                territory=v.get('territorial_scope_as_published'),jurisdiction=v.get('jurisdiction_as_published'))
