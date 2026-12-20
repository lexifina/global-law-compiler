def test_ee_layout_move_keeps_previous_evidence():
    from compiler.frontends.ee_git import lineage as ln
    path = 'seadused/igus/para-031.md'
    old = 'igus/para-031.md'
    commits, facts = [], {}
    for i, (kind, day, files, words) in enumerate([
        ('amendment','2026-04-01',[('A',old,path)],'first'),
        ('documentation','2026-11-17',[('D',old,path),('A',path,path)],'first'),
        ('correction','2026-06-12',[('M',path,path)],'changed')]):
        commits.append(dict(order=i, sha=str(i), subject='event', committed='2026-11-20',
                            trailers=[('Kind',kind),('Version-valid-from',day)],files=files))
        facts[str(i)+':'+files[-1][1]] = dict(ln.content('# § 31. Test\n'+words),blob=words)
    rows=ln.build(commits, facts, planted=True)
    assert any(r['revision']=='1' for r in rows)
    assert rows[-1]['from_date'] != '2026-11-17'
