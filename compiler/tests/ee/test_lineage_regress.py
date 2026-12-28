"""Tester regressions FLAG-10129 to FLAG-10133, copied with their assertions
unchanged from the tester regression file test_leg_a.py."""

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


def test_ee_unreadable_blob_keeps_the_earlier_date():
    """The unknown row of an unreadable version says since when the version before it was in effect;
    a second unreadable version, and one at a path whose text was deleted, have no such date."""
    rows = _ee_events([('A','x'), ('M',None), ('M',None)], ['2026-01-01','2026-02-01','2026-03-01'])
    assert [(r['relation'],r['from_date'],r['to_date'],r['note']) for r in rows[1:]] == [
        ('unknown','2026-01-01','2026-02-01','blob not readable'),
        ('unknown',None,'2026-03-01','blob not readable')]
    rows = _ee_events([('A','x'), ('D',None), ('A',None)], ['2026-01-01','2026-02-01','2026-03-01'])
    assert rows[-1]['note'] == 'blob not readable' and rows[-1]['from_date'] is None
