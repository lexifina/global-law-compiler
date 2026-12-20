# nk-zombie: provisions a binding court ruling struck (or conditioned) that a text still prints.
# Grades (precedent study 2.2): 1 = official text carries a note (a warning, overlay only, no pool flag);
# 2 = official text carries a note and our copy does not (defect of our copy); 3 = official text itself prints the
# struck words with no note (error candidate for readers; a lead, since it is a clash with higher law a court decided).
# Rules: Z-US (United States Code: Supreme Court holdings, held decision + held Code text, no note in the Code),
#        Z-DE (Germany: decision links checked on the official page; footnote there, none in our copy),
#        Z-CO (Colombia: official page strikes or tags the words; our copy prints them bare),
#        Z-NOTE (Italy, Spain: our copy carries the publisher's note of a whole strike and still prints the words; overlay).
import duckdb, json, re, hashlib, os, sys
W='/data/lint/work/flagging/newkinds'; P='/data/lint/work/precedent'
os.makedirs(W+'/zombie',exist_ok=True)
def key(*a): return 'nk-zb:'+hashlib.sha1('|'.join(map(str,a)).encode()).hexdigest()[:24]
def norm(s): return re.sub(r'\s+',' ',re.sub(r'[—–]','-',s or '')).lower()
# (usc prov, words still printed, case, cite, decision id held or None, date, effect)
US=[
 ('title-18#sec:700','knowingly mutilates, defaces, physically defiles, burns','United States v. Eichman','496 U.S. 310','flp15-us-496-310','1990-06-11','the Act cannot constitutionally be applied to flag burning as expression (First Amendment)'),
 ('title-15#sec:1052','or matter which may disparage','Matal v. Tam','582 U.S. 218','usreports-582-218','2017-06-19','the disparagement clause violates the First Amendment'),
 ('title-15#sec:1052','immoral, deceptive, or scandalous matter','Iancu v. Brunetti','588 U.S. 388',None,'2019-06-24','the bar on immoral or scandalous marks violates the First Amendment'),
 ('title-18#sec:924','or otherwise involves conduct that presents a serious potential risk of physical injury to another','Johnson v. United States','576 U.S. 591','usreports-576-591','2015-06-26','the residual clause of the Armed Career Criminal Act is void for vagueness'),
 ('title-18#sec:16','by its nature, involves a substantial risk that physical force against the person or property of another may be used in the course of committing the offense','Sessions v. Dimaya','584 U.S. 148','USREPORTS-584-148','2018-04-17','section 16(b) is void for vagueness'),
 ('title-18#sec:924','that by its nature, involves a substantial risk that physical force against the person or property of another may be used in the course of committing the offense','United States v. Davis','588 U.S. 445',None,'2019-06-24','section 924(c)(3)(B) is void for vagueness'),
 ('title-52#sec:10303','maintained on november 1, 1964, any test or device','Shelby County v. Holder','570 U.S. 529','usreports-570-529','2013-06-25','the coverage formula of section 4(b) of the Voting Rights Act is unconstitutional'),
 ('title-52#sec:30118','to make a contribution or expenditure in connection with any election','Citizens United v. FEC','558 U.S. 310','usreports-558-310','2010-01-21','the ban on corporate independent expenditures violates the First Amendment (contributions unaffected)'),
 ('title-28#sec:3702','to sponsor, operate, advertise, promote, license, or authorize by law or compact','Murphy v. NCAA','584 U.S. 453','USREPORTS-584-453','2018-05-14','the Act violates the anti-commandeering rule; its other provisions are not severable'),
 ('title-47#sec:223','patently offensive as measured by contemporary community standards','Reno v. ACLU','521 U.S. 844','flp15-us-521-844','1997-06-26','the patently offensive display provision violates the First Amendment'),
 ('title-18#sec:3501','shall be admissible in evidence if it is voluntarily given','Dickerson v. United States','530 U.S. 428','flp15-us-530-428','2000-06-26','Congress may not supersede Miranda; section 3501 does not govern admissibility'),
 ('title-47#sec:561','fully scramble or otherwise fully block','United States v. Playboy Entertainment Group','529 U.S. 803','flp15-us-529-803','2000-05-22','section 505 of the Telecommunications Act violates the First Amendment'),
 ('title-34#sec:12361','who commits a crime of violence motivated by gender','United States v. Morrison','529 U.S. 598','flp15-us-529-598','2000-05-15','the civil remedy exceeds the powers of Congress'),
 ('title-42#sec:2021e','take title to the waste','New York v. United States','505 U.S. 144','flp15-us-505-144','1992-06-19','the take-title provision is unconstitutional'),
 ('title-12#sec:5491','inefficiency, neglect of duty, or malfeasance in office','Seila Law v. CFPB','591 U.S. 197',None,'2020-06-29','the for-cause limit on removing the Director violates the separation of powers'),
 ('title-12#sec:4512','for cause by the president','Collins v. Yellen','594 U.S. 220','ot2020-055','2021-06-23','the for-cause limit on removing the Director violates the separation of powers'),
 ('title-8#sec:1409','for a continuous period of one year','Sessions v. Morales-Santana','582 U.S. 47','usreports-582-47','2017-06-12','the one-year exception for unwed citizen mothers violates equal protection; the longer period applies to all'),
 ('title-17#sec:511','shall not be immune, under the eleventh amendment','Allen v. Cooper','589 U.S. 248',None,'2020-03-23','the abrogation of state sovereign immunity is invalid'),
 ('title-47#sec:227','unless such call is made solely to collect a debt owed to or guaranteed by the united states','Barr v. AAPC','591 U.S. 610',None,'2020-07-06','the government-debt exception violates the First Amendment and is severed'),
]
NOTE=re.compile(r'(?i)(?:held|declared|found)\s+(?:to\s+be\s+)?(?:unconstitutional|invalid)|struck down|void for vagueness')
OFF={}
if os.path.exists(W+'/zombie/us_official.json'):
    for r in json.load(open(W+'/zombie/us_official.json')): OFF[(r['prov'],r['case'])]=r
def us_state(t, words, case):
    '''(printed, noted): are the struck words in the held Code text, and does the text itself note the ruling?'''
    found = t is not None and norm(words) in norm(t)
    party=[q for q in case.split(' v. ') if q not in ('United States','FEC','CFPB','NCAA','AAPC','ACLU')][0]
    noted = bool(t and (NOTE.search(t) or re.search(re.escape(party),t)))
    return found, noted
def de_keep(x):
    '''Official page footnotes this very ruling, our copy prints the same words with no note.'''
    return bool(x.get('footnote_names_decision') and x.get('ours_same_words') and 'footnote naming the ruling; our copy has no note' in str(x.get('state','')))
def co_kind(x):
    return 'Struck by a court, still printed' if x['kind']=='struck words printed as live' else 'Binding condition not shown'
def run():
    c=duckdb.connect(); out=[]; overlay=[]; tests=[]
    ids=[u[0] for u in US]
    rows=dict(c.execute("select prov_id,text from read_parquet('/data/lint/index/us/provisions.parquet') where prov_id in (select unnest(?))",[ids]).fetchall())
    urls=dict(c.sql("select act_id,official_url from read_parquet('/data/lint/index/us/acts.parquet')").fetchall())
    held=set(l.split(',')[0] for l in open('/data/lint/jud/corpora/us-scotus/decisions.csv'))
    for pid,words,case,cite,did,date,eff in US:
        t=rows.get(pid)
        found, noted = us_state(t, words, case)
        dh = bool(did and did in held)
        tests.append(dict(rule='Z-US',prov=pid,case=case,printed=found,note_in_copy=noted,decision_held=dh))
        if not found or noted: continue
        oc=OFF.get((pid,case),{})
        g=2 if (oc.get('unconst_note') or oc.get('case_named')) else (3 if oc.get('printed') else None)
        out.append(dict(key=key('us',pid,cite),cc='us',level='acts',lang='en',act=pid.split('#')[0],prov=pid,kind='Struck by a court, still printed',
            words=words,url=urls.get(pid.split('#')[0]),status='lead' if g==3 else 'flag',detector='nk-zombie',version='0.1',rule='Z-US',grade=g,official=oc.get('url'),
            why=(f"{case}, {cite} ({date}): {eff}. The official Code ({oc.get('edition')}) prints these words with no note of the ruling. Is the text as printed misleading on the law as applied?" if g==3 else
                 f"{case}, {cite} ({date}): {eff}. The official Code carries a constitutionality note; our copy prints the words with none. Copy defect." if g==2 else
                 f"{case}, {cite} ({date}): {eff}. Our copy prints these words with no note; official page not yet checked."),
            ruling=dict(case=case,cite=cite,date=date,decision=did if dh else None,held=dh)))
    # Germany: decision links checked on the official page
    for x in json.load(open(P+'/official-checks/prec/de_checked.json')):
        if de_keep(x):
            out.append(dict(key=key('de',x['prov_id'],x['az']),cc='de',level='acts',lang='de',act=x['act'],prov=x['prov_id'],kind='Struck by a court, still printed' if x['type'] in ('void',) else 'Binding condition not shown',
              words=f"§ {x['sec']}",url=x.get('act_url'),status='flag',detector='nk-zombie',version='0.1',rule='Z-DE',grade=2,
              why=f"BVerfG {x['az']} ({x['date']}, {x['type']}): the official page footnotes the ruling; our copy prints the section with no note. Copy defect, not an error of the official text.",
              ruling=dict(az=x['az'],date=x['date'],type=x['type'],decision=x['decision'])))
    # Colombia: official page strikes or tags; our copy bare
    for x in json.load(open(P+'/official-checks/prec/co_cmp.json')):
        k=co_kind(x)
        out.append(dict(key=key('co',x['prov'],x['kind']),cc='co',level='acts',lang='es',act=x['prov'].split('#')[0],prov=x['prov'],kind=k,
            words=(x.get('words') or [''])[0][:200] or '; '.join(x.get('tags',[]))[:120],url=x['url'],status='flag',detector='nk-zombie',version='0.1',rule='Z-CO',grade=2,
            why=("The official page strikes these words through (unconstitutional, deferred effect); our copy prints them as live text." if x['kind']!='condition not shown'
                 else f"The official page tags this article {'; '.join(x.get('tags',[]))[:80]}; our copy shows no trace of the condition. Copy defect."),ruling=None))
    # Italy, Spain: our copy carries a whole-strike note and still prints the words -> overlay (grade 1)
    S=json.load(open(P+'/out/stock_sets.json'))
    for cc in ('it','es'):
        for pid in S[cc]['whole']:
            overlay.append(dict(cc=cc,prov=pid,grade=1,kind='struck whole (publisher note in our copy)'))
    json.dump(overlay,open(W+'/zombie/overlay_grade1.json','w'))
    json.dump(tests,open(W+'/zombie/us_checks.json','w'),indent=0)
    with open(W+'/zombie/flags.jsonl','w') as f:
        for r in out: f.write(json.dumps(r,ensure_ascii=False)+'\n')
    import collections
    print('flags',len(out),collections.Counter((r['rule'],r['grade']) for r in out),'overlay',len(overlay))
    print('us not printed or noted:',[(t['prov'],t['case']) for t in tests if not t['printed'] or t['note_in_copy']])
if __name__=='__main__': run()
