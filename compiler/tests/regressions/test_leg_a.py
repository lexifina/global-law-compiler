import pytest

def test_mixed_order():
    from compiler.frontends.clml.scan import scan, el_text
    data = b"<Text>before <Emphasis>not</Emphasis> after</Text>"
    elements, spans = scan(data)
    index = {}
    for t in spans:
        index.setdefault(t[2], []).append(t)
    assert el_text(data, elements, index, 0) == "before not after"

@pytest.mark.parametrize("route", ["input", "return", "of", "rows"])
def test_irrevocable(route):
    from compiler.ids.tombstone import Tombstones, tombstone, IdentityError
    key = "d" * 64
    record = tombstone(key, "source", "2026-01-01", "2026-01-01T00:00:00Z", "publisher", "licence", None, False)
    ledger = Tombstones()
    result = ledger.add(record)
    candidate = {"input": record, "return": result, "of": ledger.of(key)[0], "rows": ledger.rows[0]}[route]
    try:
        candidate["text_retained"] = True
    except TypeError:
        pass
    with pytest.raises(IdentityError):
        ledger.check_served([key])

def test_registry_pin():
    from compiler.ids.registry import Registry, IdentityError
    registry = Registry()
    token = registry.mint('provision', 'first_seen', '1')
    pin, before = registry.head(), registry.snapshot()
    try:
        registry.require(token)['kind'] = 'work'
    except TypeError:
        pass
    try:
        registry.verify_against(pin)
    except IdentityError:
        return
    assert registry.snapshot() == before


def test_exact_label():
    from compiler.frontends.ee_git.labels import parse_heading
    assert parse_heading('# §54². Test')['label'] == '§54²'

@pytest.mark.parametrize('pair', [(0,3,-3,3),(0,4,0,4),(0,1,0,1)])
def test_interval(pair):
    from compiler.ids.spans import interval_pairs, IdentityError
    data = '§a'.encode()
    assert interval_pairs(data, data, [(0,3,0,3)], 'equal')
    with pytest.raises(IdentityError):
        interval_pairs(data, data, [pair], 'equal')


def test_pin():
    from compiler.store.manifest import validate_manifest, StoreError
    h = 'd'*64
    identity = dict(contract_version='1', resolver_version='1', hash_encoding='1', registry_snapshot=h, registry_rows=1)
    unit = dict(source=dict(kind='snapshot',id='example'),adapter_version='1',build_key=h,tree=h,source_list=h,licence='closed',counts={})
    m = dict(manifest_version=1,release='test',schema_version='1',compiler_version='1',resolver_version='1', identity=identity,rights_policy='closed',overlay_digest=None,licence_summary={},validation={},cut={},units={'test':unit})
    validate_manifest(m)
    identity['resolver_version']='2'
    with pytest.raises(StoreError):
        validate_manifest(m)


def test_lineage_integrity():
    from compiler.ids.lineage import Lineage, event, IdentityError
    def make(w='w1',a='A',b='B',candidate=False,sup=None):
        return event(w,'v1','v2','renumbered',[a],[b],None,'text_comparison' if candidate else 'publisher_marks',{'text':'a'*64,'start':1,'end':2},1000 if candidate else None,sup)
    r = make()
    ledger = Lineage([r])
    try:
        ledger.add(make(w='w2',candidate=True,sup=r['event_id']))
    except IdentityError:
        pass
    assert ledger.accepted('w1','v1','v2') == [r]


def test_successor_unique():
    from compiler.ids.lineage import Lineage, event, IdentityError
    with pytest.raises(IdentityError):
        Lineage([event('w1','v1','v2','renumbered',[a],['B'],None,'publisher_marks',{'text':'a'*64,'start':1,'end':2}) for a in ['A','C']]).accepted('w1','v1','v2')


@pytest.mark.parametrize('s',['a/b','1-2','é','一','§','a%20'])
def test_escape(s):
    from compiler.frontends.clml.labels import canon,roundtrip_ok
    assert roundtrip_ok(s,canon(s))
    assert bytes.fromhex(canon('é').replace('%','')) == 'é'.encode()

def test_range_tail():
    from compiler.frontends.ee_git.labels import parse_heading
    assert parse_heading('# § 7 – § 9¹.')['key'] == '7..9_1'
    assert parse_heading('# § 7 – § 9¹. Range')['key'] in ('7..9_1', None)


def test_alias_pin():
    from compiler.ids.registry import Registry
    from compiler.ids.crosswalk import Crosswalk, alias
    registry = Registry()
    a, b = [registry.mint('provision','first_seen',str(n)) for n in (1,2)]
    w = Crosswalk(registry)
    row = alias('pub','s','one',a,{'text':'a'*64,'start':1,'end':2})
    w.add_alias(row)
    assert w.lookup('s','one')['targets'] == [a]
    try:
        row['target'] = b
    except TypeError:
        pass
    assert w.lookup('s','one')['targets'] == [a]


def test_store_shard():
    from compiler.store.core import StoreCore, StoreError
    from pathlib import Path
    import hashlib, os, tempfile
    with tempfile.TemporaryDirectory(dir=os.environ.get('GLC_TEST_TMP')) as base:
        root = Path(base)/'store'
        s = StoreCore.init(root)
        data = b'shard probe'
        key = hashlib.sha256(data).hexdigest()
        outside = Path(base)/'outside'
        outside.mkdir()
        (root/'objects'/key[:2]).symlink_to(outside, target_is_directory=True)
        try:
            s.put_blob(data)
        except StoreError:
            pass
        assert not list(outside.iterdir())


def _ee_fixture(date):
    from compiler.frontends.ee_git import versions as v
    path='ps/para-7.md'
    c=dict(order=0,sha='1'*40,committed='2026-03-02',authored='2026-03-01',
           subject='PS (RT I, 02.02.2026, 3)',trailers=[('In-force',date)],files=[('M',path,path)])
    return v,c


def test_ee_missing_blob():
    v,c=_ee_fixture('2026-02-28')
    try:
        rows=v.build([c],{})
    except (KeyError,ValueError):
        return
    assert not any('#' in r['subject'] and r['assertion']=='in_force' for r in rows['version'])


def test_ee_calendar():
    v,c=_ee_fixture('2026-02-29')
    try:
        d=v.effective(c['trailers'])[0]
    except ValueError:
        return
    assert d is None


def test_ee_dual_dates():
    import json
    v,c=_ee_fixture('1992-07-03')
    c.update(subject='PS: algtekst (RT 1992, 26, 349)',committed='1992-07-03')
    c['trailers'] += [('Version-valid-from','2002-06-01'),('Published','1992-07-06 (RT 1992, 26, 349)')]
    a=v.build([c],{c['sha']+':ps/para-7.md':dict(blob='2'*40,first='# § 7.',repealed=False)})
    assert any(x['as_at']=='2002-06-01' for x in a['expression'])
    evidence=json.dumps([{k:y for k,y in x.items() if k!='recorded_on'} for t in ('version','event','source') for x in a[t]])
    assert '1992-07-03' in evidence

@pytest.mark.parametrize('body', ['[Käesolevast tekstist välja jäetud.]','–'])
def test_ee_marker(monkeypatch,body):
    v,c=_ee_fixture('2024-02-29')
    from types import SimpleNamespace
    data=('# § 7.\n\n'+body+'\n').encode()
    payload=b'a'*40+b' blob '+str(len(data)).encode()+b'\n'+data+b'\n'
    monkeypatch.setattr(v.subprocess,'run',lambda *args,**kwargs:SimpleNamespace(stdout=payload))
    facts=v.blob_facts('fixture',[c['sha']+':ps/para-7.md'])
    rows=v.build([c],facts)
    for r in rows['version']:
        if '#' in r['subject']:
            assert r['assertion'] not in ('repealed','in_force')

@pytest.mark.parametrize('body', ['[Käesolevas tekstist välja jäetud.]','[Käesolevasttekstistväljajäetud]','[Käesolevast tekstist välja jäetud] (õ) 8.03.2006 16:30'])
def test_ee_variant(monkeypatch,body):
    test_ee_marker(monkeypatch,body)

@pytest.mark.parametrize('key',['Ref','Start','End'])
def test_clml_error_attr(key):
    from compiler.frontends.clml.scan import scan
    for attrs in [f'err:{key}="missing" {key}="target"',f'{key}="target" err:{key}="missing"']:
        e=scan(f'<Section xmlns:err="http://www.legislation.gov.uk/namespaces/error" {attrs}/>'.encode())[0][0]
        assert e.attrs.get(key)=='target'
        assert 'missing' in e.attrs.values()

@pytest.mark.parametrize('fault',['occurrence','extra_coord','ambiguous_target','blank_reason','time_conflict'])
def test_leg_ref(fault):
    from fixtures.synth import build
    from glcv.checks import run_all
    b=build()
    assert all(r['ok'] for r in run_all(b)[0])
    row=b.rows('reference')[0]
    if fault=='occurrence':
        row.update(resolution='resolved',target_instrument=b.rows('node')[0]['node_key'],explanation=None)
    elif fault=='extra_coord':
        row['span']=list(row['span'])+[9000]
    elif fault=='ambiguous_target':
        row.update(resolution='ambiguous',target_instrument='w:ee/seadus-1',explanation='multiple candidates')
    elif fault=='blank_reason':
        row.update(resolution='not_found',explanation='  ')
    elif fault=='time_conflict':
        row.update(temporal_mode='ambulatory',static_date='2022-02-02')
    assert any(not r['ok'] for r in run_all(b)[0])

def test_page_map_stream():
    from compiler.ids.spans import text_record, IdentityError
    try:
        r = text_record(b'a', b'raw', 'read@1', 'a'*64, 'text_layer', iter([(1,0,1)]))
    except IdentityError:
        return
    assert r['page_map'] == [[1,0,1]]


def _uk_emit(xml):
    from compiler.frontends.clml import run
    out = {}
    rec=dict(id='uksi/2000/1', version='made', holding='held', path='1.xml', original_url='https://www.legislation.gov.uk/uksi/2000/1')
    run.adapter.emit(out,rec,xml,{'uksi/2000/1'},run.keys,'test')
    return out


def test_uk_editorial_count():
    out = _uk_emit(b'<Legislation NumberOfProvisions="1"><ExplanatoryNotes><P1group><P1><Pnumber>1</Pnumber><Text>Note</Text></P1></P1group></ExplanatoryNotes></Legislation>')
    from glcv.checks import c03_counts, Index
    from glcv.bundle import Bundle
    assert c03_counts(Index(Bundle({},out,out.pop('_blobs'))))['ok']
    assert any(n['kind']=='note' or n['kind']=='editorial' for n in out['node'])


def test_uk_index_balance():
    from compiler.frontends.clml import run
    from glcv.checks import c08_index, Index
    from pathlib import Path
    from unittest import SkipTest
    for base in (run.CORPUS, run.INDEX):
        root = Path(base).absolute()
        if any(d.is_symlink() or (d/'SEALED.md').exists() for d in (*reversed(root.parents), root)):
            raise SkipTest('restricted holding or index')
        if not root.is_dir():
            raise SkipTest('requires mounted UK holding and index')
    name='uksi/2003/1702'
    b,_=run.build([name],run.manifest(),run.index_acts(),'test')
    assert c08_index(Index(b))['ok']

@pytest.mark.parametrize('prefix',['https://notlegislation.gov.uk','https://example.invalid/legislation.gov.uk'])
def test_uk_target_authority(prefix):
    out=_uk_emit(('<Legislation><Citation URI="'+prefix+'/id/uksi/2000/1">see</Citation></Legislation>').encode())
    assert not any(r['resolution']=='resolved' for r in out.get('reference',[]))

@pytest.mark.parametrize('xml',[b'<InternalLink Ref="s1">section one</InternalLink>', b'<Citation URI="urn:unmapped">Act</Citation>'])
def test_uk_target_missing(xml):
    out=_uk_emit(b'<Legislation>'+xml+b'</Legislation>')
    assert out.get('reference') or out.get('quarantine')

@pytest.mark.parametrize('row',[(True,False,True),(.5,0,1)])
def test_page_map_stream_coordinates(row):
    from compiler.ids.spans import text_record, IdentityError
    with pytest.raises(IdentityError):
        text_record(b'a', b'raw', 'read@1', 'a'*64, 'text_layer', [row])


def test_page_map_stream_inner():
    from compiler.ids.spans import text_record, IdentityError
    try:
        r = text_record(b'a', b'raw', 'read@1', 'a'*64, 'text_layer', [iter((1,0,1))])
    except IdentityError:
        return
    assert r['page_map'] == [[1,0,1]]


def test_cross_shard():
    from fixtures.synth import build
    from glcv import checks, accept
    b, other = build(), build()
    row = b.rows('reference')[0]
    work='w:uk/uksi/2001/911'
    assert work not in checks.held_works(checks.Index(b))
    other.rows('tree')[0]['work']=work
    assert work in checks.held_works(checks.Index(other))
    row.update(resolution='resolved',target_instrument=work,explanation=None)
    def ok(corpus):
        return next(r for r in checks.run_all(b,corpus)[0] if r['check']=='C05_references')['ok']
    assert not ok(None)
    assert ok(accept.corpus_map([other]))


def _ee_events(paths, days):
    from compiler.frontends.ee_git import lineage as ln
    commits, facts = [], {}
    for i, ((status, body), day) in enumerate(zip(paths, days)):
        path = 'seadused/hkms/para-005.md'
        commits.append(dict(order=i, sha=str(i), subject='revision', committed='2026-11-18',
                            trailers=[('Version-valid-from',day)], files=[(status,path,path)]))
        if body:
            facts[str(i)+':'+path] = ln.content('# § 5. Test\n'+body)
    return ln.build(commits, facts, planted=True)


def test_ee_chain_gap():
    rows = _ee_events([('A','x'), ('M',None), ('M','x')], ['2026-01-01']*3)
    assert rows[-1]['relation']=='unknown'


def test_ee_chain_time():
    rows = _ee_events([('A','x'), ('M','y')], ['2026-11-17','2026-06-12'])
    assert not any(r['from_date'] and r['to_date'] and r['from_date']>r['to_date'] and r['relation']!='unknown' for r in rows)


def _ee_pair(before, after):
    from compiler.frontends.ee_git import lineage as ln
    def items(rows):
        return [(p,k,ln.content('# § '+k+'. Test\n'+s)) for p,k,s in rows]
    return ln.pair_commit('hkms',items(before),items(after),dict(order=2,sha='2',committed='2026-01-01'),{},None)


def test_ee_chain_changed_rename():
    assert _ee_pair([('a','1','old')],[('b','1','new')])[0]['relation']=='text_changed'


def test_ee_chain_duplicate():
    old=[('a','1','x'),('b','2','x')]
    for before in (old,old[::-1]):
        assert not any(r['relation']=='renumbered_from' for r in _ee_pair(before,[('c','3','x')]))


def test_ee_chain_consumed():
    rows=_ee_pair([('a','1','x')],[('a','1','y'),('b','2','x')])
    assert sum(r['from_path']=='a' for r in rows)==1
