"""Synthetic parallel Cellar manifestations: identity, page order and text coverage."""
import hashlib
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../frontends')))


def _row():
    return dict(id='62022CJ0023', celex='62022CJ0023', language='en', dates={'adopted': '2024-02-05'},
                retrieval_url='https://example.invalid/DOC_1', text_file='texts/62022CJ0023.html',
                official_url='https://example.invalid/judgment', licence_note='retention only',
                attribution='credit', institution='Court of Justice', retrieved_utc='2025-01-02T00:00:00Z',
                ecli=['ECLI:EU:C:2024:11'], sha256='2'*64)


def test_cellar_record_address_and_credit():
    from courts_repo import rules_cellar as C
    r = C.prepare_row(_row())
    assert r['court_id'] == 'cjeu-cellar-cj' and r['decision_id'] == '62022CJ0023'
    a = C.record(r['court_id'], r)
    assert a['retrieved_at'] == _row()['retrieved_utc'] and a['retrieved_from'] == _row()['retrieval_url']
    assert 'credit' in a['licence'] and 'retention only' in a['licence']
    assert a['rights']['release_outside'] != 'yes' and 'commit' not in a
    m = _row(); del m['retrieved_utc']
    m.update(publication_witness=dict(ledger='/ledger', source_item=m['retrieval_url'],
                                      retrieval_basis='deposited bytes', peer_file='same.pdf'))
    a = C.record(r['court_id'], C.prepare_row(m))
    assert C.PIN in a['release'] and 'deposited bytes' in a['retrieval_basis'] and 'retrieved_at' not in a


def test_cellar_fail_closed():
    from courts_repo import rules_cellar as C
    for patch in [dict(text_file='../x.html'), dict(celex='62022TJ0023'), dict(licence_note=''),
                  dict(retrieval_url=''), dict(retrieved_utc=None), dict(ecli=['a', 'b'])]:
        try:
            C.prepare_row(dict(_row(), **patch))
        except ValueError:
            continue
        raise AssertionError(patch)


def _labels(pages):
    from courts_repo import rules_cellar as C
    data = b''; pm = []
    for i, text in enumerate(pages):
        start = len(data); data += (text+'\n').encode()
        pm.append([i+1, start, len(data)])
    us, kinds, labels = C.layout(data, pm)
    last = 0
    for s, e, t in us:
        assert s >= last and not data[last:s].strip() and data[s:e].decode() == t
        last = e
    assert not data[last:].strip()
    return {t: (*kinds[i], labels.get(i)) for i, (_, _, t) in enumerate(us)}


def test_cellar_english_print():
    rows = _labels(['JUDGMENT OF THE COURT\nIn Case C-23/22,\nJudgment\n1\n\nThe first\nrequest.\nLegal context\nEU law\nThe Charter\n2\n\nA quoted list:\n1. One\n2. Two\nECLI:EU:C:2024:11\n\n1',
                    'JUDGMENT OF 5. 2. 2024 – CASE C-23/22\nSHORT TITLE\n\n3\n\nThe third.\nCosts\n4\n\nCosts apply.\nOn those grounds, the Court hereby rules:\n1. The answer.\n2. The next.\n[Signatures]\n\n2\n\nECLI:EU:C:2024:11'])
    assert rows['1\n\nThe first\nrequest.'] == ('reasoning', 'paragraph', '1')
    assert rows['3\n\nThe third.'][2] == '3'
    for s in ['Legal context', 'EU law', 'The Charter', 'Costs']:
        assert rows[s][1] == 'heading'
    assert rows['1'][1] == rows['2'][1] == 'note'
    assert rows['1. The answer.'] == ('operative_part', 'paragraph', '1.')
    assert rows['[Signatures]'][1] == 'signature'


def test_cellar_french():
    rows = _labels(['ARRÊT DU TRIBUNAL\nrend le présent\nArrêt\n1\n\nPar requête écrite.\nCadre juridique\n2\n\nLe droit.\nSur les dépens\n3\n\nLes dépens.\nPar ces motifs,\nLE TRIBUNAL\ndéclare et arrête :\n1) Le recours est rejeté.\n2) Les dépens.\nAinsi prononcé.'])
    assert rows['Cadre juridique'][1] == rows['Sur les dépens'][1] == 'heading'
    assert rows['2) Les dépens.'] == ('operative_part', 'paragraph', '2)')
    assert rows['Ainsi prononcé.'][1] == 'signature'


def test_cellar_markup_tree():
    from courts_repo import rules_cellar as C, run
    src = '<body><p>JUDGMENT OF THE COURT</p><p>Judgment</p><p>1</p><p>First.</p><p>Costs</p><p>2</p><p>Second.</p><p>On those grounds, the Court hereby rules:</p><p>1)</p><p>Text &amp; text.</p></body>'
    r = C.prepare_row(dict(_row(), sha256=hashlib.sha256(src.encode()).hexdigest()))
    run.install()
    b, stats = run.CR.build_shard(r['court_id'], [dict(r, _text=src)], 'test')
    assert stats[0]['valid'] and stats[0]['sha_ok'] and stats[0]['operative'] == 1, stats
    assert b.rows('text')[0]['method'] == 'markup_stripped'
    assert [n['label_raw'] for n in b.rows('node') if 'label_raw' in n] == ['1', '2', '1)']
    assert not b.rows('party') and not b.rows('decision')[0]['official_ids']


def test_cellar_screen_both_languages():
    from courts_repo import b1_cellar as B
    for line in ['Le présent arrêt comporte 16 points.', 'Cet arrêt contient 18 paragraphes.',
                 'This judgment consists of\n22 paragraphs.', 'The present judgment comprises 42 points.']:
        assert B.screen([('c/k', line.encode())])['applicable'] == 1, line
    assert B.screen([('c/k', b'See paragraphs 5 and 6 of the judgment.')])['proven_no_declaration'] == 1
    assert B.screen([('c/k', 'un total de 12 points'.encode())])['unknown'] == 1


def test_cellar_pin_and_integrity():
    import json
    from pathlib import Path
    import tempfile
    from courts_repo import b1_cellar as B
    with tempfile.TemporaryDirectory() as d:
        stage = Path(d)
        (stage/'texts').mkdir()
        m = dict(_row(), sha256=hashlib.sha256(b'x').hexdigest(), count_coverage=False)
        (stage/m['text_file']).write_bytes(b'x')
        manifest = stage/'metadata.jsonl'
        manifest.write_text(json.dumps(m)+'\n')
        pin = hashlib.sha256(manifest.read_bytes()).hexdigest()
        assert list(B.inputs(stage, pin)) == ['cjeu-cellar-cj/62022CJ0023']
        for what in ['manifest', 'raw', 'twice', 'sealed']:
            if what == 'raw':
                (stage/m['text_file']).write_bytes(b'y')
            if what == 'twice':
                (stage/m['text_file']).write_bytes(b'x'); manifest.write_text((json.dumps(m)+'\n')*2)
            if what == 'sealed':
                manifest.write_text(json.dumps(m)+'\n'); (stage/'texts/SEALED.md').touch()
            try:
                B.inputs(stage, '1'*64 if what == 'manifest' else hashlib.sha256(manifest.read_bytes()).hexdigest())
            except ValueError:
                continue
            raise AssertionError(what)


def test_cellar_held_paths():
    import json
    import tempfile
    from pathlib import Path
    from courts_repo import b1_cellar as B, rules_cellar as C
    with tempfile.TemporaryDirectory() as d:
        stage = Path(d)
        (stage/'texts').mkdir()
        m = dict(_row(), sha256=hashlib.sha256(b'x').hexdigest(), count_coverage=False)
        (stage/m['text_file']).write_bytes(b'x')
        manifest = stage/'metadata.jsonl'
        manifest.write_text(json.dumps(m)+'\n')
        pin = hashlib.sha256(manifest.read_bytes()).hexdigest()
        r = dict(C.prepare_row(m), _file=str(stage/'unavailable'))
        C.bind(r, stage, pin)
        assert Path(r['_file']) == stage/m['text_file']
        for change in [dict(_path='../texts/62022CJ0023.html'), dict(sha256='e'*64)]:
            try:
                C.bind(dict(r, **change), stage, pin)
            except ValueError:
                continue
            raise AssertionError(change)
        B.prepare(stage/'out', stage, pin)
        assert (stage/'out'/'sample.txt').read_text() == 'cjeu-cellar-cj/62022CJ0023\n'


def test_cellar_count_review_is_text_bound():
    from courts_repo import b1_cellar as B
    cited = b'The draft contains 19 articles.'
    declared = b'This judgment contains 19 articles.'
    review = {hashlib.sha256(t).hexdigest(): 'draft' for t in (cited, declared)}
    res = B.screen([('c/a', cited), ('c/b', cited+b' change'), ('c/c', declared)], review)
    assert (res['proven_no_declaration'], res['unknown'], res['applicable']) == (1, 1, 1)
    assert res['proven_split'] == dict(no_pattern=0, read_not_declaration=1)
    assert res['unknown_ids'][0]['id'] == 'c/b'
    assert res['read_not_declaration'][0]['read_as'] == 'draft'


def test_cellar_extract_and_wide_labels():
    rows = _labels(['Judgment 2\n1\n\nThe claim.\n* Language of the case: French.\n'
                    '1\nThe list of the parties.\n2\nOnly the paragraphs of the present judgment selected.\n'
                    'EN\nECLI:EU:T:2024:10\n1',
                    'Background to the dispute\n2\n\nThe applicants.\n…\n916\n\nThe objections.\n…\n'
                    '1040 Moreover, this\nfollows.\n1041 Next.\nOn those grounds, the Court hereby rules:'])
    assert rows['Judgment 2'] == ('reasoning', 'heading', None)
    assert rows['2\n\nThe applicants.'][-1] == '2'
    assert rows['916\n\nThe objections.'][-1] == '916'
    assert rows['1040 Moreover, this\nfollows.'][-1] == '1040'
    assert rows['1041 Next.'][-1] == '1041'
    assert list(r[-1] for r in rows.values() if r[-1]) == ['1', '2', '916', '1040', '1041']


def test_cellar_extract_not_starting_at_one():
    rows = _labels(['Judgment 1\nLaw\n…\n* Language of the case: French.\n1\n'
                    'Only the paragraphs of the present judgment are reproduced.\nEN\nECLI:EU:T:2024:10\n1',
                    '37\n\nFirst held paragraph.\n38\n\nNext.'])
    assert [r[-1] for r in rows.values() if r[-1]] == ['37', '38']


def test_cellar_folio_into_quoted_recital():
    rows = _labels(['Judgment\n1\n\nFirst.\nECLI:EU:C:2024:20\n1',
                    '(26)\n\n2\n\nThe authority shall\nact.\n(27)\n\nNext.\n(28)\n\nFurther.\n(29)\n\nEnd.\nECLI:EU:C:2024:20',
                    '2\n\nThe reference.\n3\n\nOther.\nECLI:EU:C:2024:20\n3'])
    assert rows['2'][1] == 'note' and rows['2\n\nThe reference.'][-1] == '2'
    assert rows['3\n\nOther.'][-1] == '3'


def test_cellar_table_cells_and_inner_ordinals():
    rows = _labels(['Judgment\n1\n\nThese are extracts from a tariff:\n1\n\nOther\n\n2\n\np/st\n\n0409\n\n4\n\n…\n2\n\nSecond.\n3\n\nThird.'])
    assert rows['2\n\nSecond.'][-1] == '2'
    assert [r[-1] for r in rows.values() if r[-1]] == ['1', '2', '3']


def test_cellar_extract_wrapped_year_is_not_a_gutter_label():
    rows = _labels(['Judgment\n(EXTRACTS)\n…\n12\n\nThe order of 6 May\n2017 was made.\n'
                    '13\n\nThe reasons.\n…\n2019 The final paragraph.'])
    assert [r[-1] for r in rows.values() if r[-1]] == ['12', '13', '2019']


def test_cellar_footer_before_table():
    rows = _labels(['Judgment\n1\n\nThe table.\nECLI:EU:T:2026:111\n'
                    'A1\nA2\nA3\nA4\nB1\nB2\nB3\nB4\n1'])
    assert rows['ECLI:EU:T:2026:111'][1] == rows['1'][1] == 'note'


def _columns(interlude='', ambiguous=False):
    from courts_repo import rules_cellar as C
    s = 'Arrêt\n1\n\n2\n\nLa première règle apparaît dans ces pages.\n'
    t = 'La deuxième règle se trouve à la suite.'
    d = (s + interlude + t + '\n\n3\n\nSuite.').encode()
    pages = [(1, 0, len(d))]

    def words(src, p):
        assert p == 1
        return [(32, 100, '1'), (32, 127, '2'), (49, 97, s.splitlines()[-1]), (49, 124, t)] + (
            [(32, 201, '1')] if ambiguous else [])

    us, kinds, labels = C.layout(d, pages)
    nodes, _, pieces, owners = C.build(C.K.hashed_key('tree', ['fixture']), 'h', d, us, kinds, labels, pages, b'', words)
    segs = [x for n in nodes if n['kind'] == 'paragraph' for x in n['segments']]
    assert sorted((a, b) for _, a, b, _ in segs) == [(a, b) for a, b, _ in pieces[1:]]
    assert all(p[2] == d[p[0]:p[1]].decode() and any(x[1:3] == list(p[:2]) for x in owners[i]['segments'])
               for i, p in enumerate(pieces))
    return [[d[a:b].decode() for _, a, b, _ in n['segments']] for n in nodes if n['kind'] == 'paragraph']


def test_two_gutters_separated_only_by_linefeed():
    a, b, c = _columns()
    assert a == ['1', 'La première règle apparaît dans ces pages.']
    assert b == ['2', 'La deuxième règle se trouve à la suite.']
    assert c == ['3\n\nSuite.']


def test_interposed_quote_keeps_its_own_range():
    a, b, q, c = _columns('\n« Citation »\n\n')
    assert a[0] == '1' and a[1].startswith('La première') and b[0] == '2' and b[1].startswith('La deuxième')
    assert q == ['« Citation »']


def test_ambiguous_gutter_fails_closed():
    try:
        _columns(ambiguous=True)
    except ValueError as e:
        assert 'gutter' in str(e)
    else:
        raise AssertionError('ambiguous gutter accepted')


def test_tj_contents_after_order_are_not_disposition_items():
    from courts_repo import rules_cellar as C
    for head in ('Contents', 'Table of contents', 'Table of Contents', 'Table des matières'):
        data = ('Judgment\n1\n\nContents\nOn those grounds, the court\n1. Dismisses\n2. Orders\n'
                'Delivered in open court\nECLI:EU:T:2023:1\n1\n'+head+'\n1. Jurisdiction\n2. Merits').encode()
        us, ks, labels = C.layout(data, [(1, 0, len(data))])
        assert list(labels.values()) == ['1', '1.', '2.']
        assert [kind for sec, kind in ks[-3:]] == ['note']*3
        assert us[1][2].endswith('Contents') and ks[1][1] == 'paragraph'


def test_extract_omission_crosses_print_boundary():
    rows = _labels(['Judgment\n(EXTRACTS)\n1\n\nFirst.\n…\nECLI:EU:T:2026:111\n1',
                    'JUDGMENT OF 12. 1. 2026\nCASE T-1/20\n\n2099 Later.\n2100 Last.'])
    assert [r[-1] for r in rows.values() if r[-1]] == ['1', '2099', '2100']


def test_cellar_section_typography_is_page_local():
    from courts_repo import rules_cellar as C
    a = 'Arrêt\n1\nFin.\nSur le moyen tiré de l’absence\nde motifs\nArguments des parties\n2\nSuite.\n'.encode()
    b = 'Sur le moyen tiré de l’absence\nSans style\n3\nSuite.\n'.encode()
    pdf = '''<page number="1">
    <fontspec id="2" size="17" family="WarnockPro-It"/>
    <fontspec id="3" size="17" family="WarnockPro-It+20"/>
    <text top="400" left="74" width="150" font="2">Sur le moyen tiré de l</text>
    <text top="396" left="225" width="85" font="3">’absence</text>
    <text top="420" left="74" width="106" font="2">de motifs</text>
    <text top="464" left="74" width="220" font="2">Arguments des parties</text>
    </page><page number="2">
    <text top="230" left="74" width="43" font="2">Sans</text>
    </page>'''
    us, kinds, labels = C.layout(a+b, [[1, 0, len(a)], [2, len(a), len(a+b)]], C.print_titles(pdf))
    assert [t for i, (_, _, t) in enumerate(us) if kinds[i][1] == 'heading'] == [
        'Arrêt', 'Sur le moyen tiré de l’absence\nde motifs', 'Arguments des parties']
    assert [us[i][2] for i in labels] == [
        '1\nFin.', '2\nSuite.\nSur le moyen tiré de l’absence\nSans style', '3\nSuite.']


def test_cellar_only_full_unique_styled_lines():
    from courts_repo import rules_cellar as C
    d = b'Judgment\n1\nIntro.\nNew heading\nRepeated\nRepeated\nBody text\n2\nEnd.\n'
    xml = '''<page number="1"><fontspec id="1" size="18" family="WarnockPro-BoldIt"/>
    <text top="200" left="74" width="110" font="1"><b>New heading</b></text>
    <text top="242" left="74" width="110" font="1">Repeated</text>
    <text top="280" left="45" width="120" font="1">Body text</text></page>'''
    us, kinds, labels = C.layout(d, [[1, 0, len(d)]], C.print_titles(xml))
    assert [t for i, (_, _, t) in enumerate(us) if kinds[i][1] == 'heading'] == ['Judgment', 'New heading']
    assert list(labels.values()) == ['1', '2']


def test_cellar_web_heading_classes():
    from courts_repo import rules_cellar as C
    src = b'''<body><p>Judgment</p><p>1</p><p>Done.</p><p class="coj-title-grseq-3">The <span>plea</span> &amp; grounds</p><p class="title-grseq-2">Evidence</p><p class="normal">Other</p><p>2</p><p>Done.</p></body>'''
    data, _ = C.text(src, 'text/html')
    us, kinds, labels = C.layout(data, None, C.web_titles(src))
    assert [t for i, (_, _, t) in enumerate(us) if kinds[i][1] == 'heading'] == ['Judgment', 'The plea & grounds', 'Evidence']
    assert list(labels.values()) == ['1', '2']


def test_unstyled_french_title_followed_by_subheading():
    from courts_repo import rules_cellar as C
    d = ('Arrêt\n1\nFin.\nSur le moyen tiré de l’erreur de droit\n– Arguments des parties\n'
         '2\nSur le même point, il conclut.\nArguments des parties\n3\nSuite.').encode()
    us, ks, ls = C.layout(d, [[1, 0, len(d)]])
    assert [t for i, (_, _, t) in enumerate(us) if ks[i][1] == 'heading'] == [
        'Arrêt', 'Sur le moyen tiré de l’erreur de droit', '– Arguments des parties', 'Arguments des parties']
    assert [us[i][2] for i in ls] == ['1\nFin.', '2\nSur le même point, il conclut.', '3\nSuite.']


def test_cellar_emphasis_at_prose_pitch_is_not_a_title():
    from courts_repo import rules_cellar as C
    d = (b'Judgment\n1\nAs set out in\nThe example decision\n(C-12/20), the applicant must act.\n'
         b'The first part\n(a)\n2\nDetails.\n')
    xml = '''<page number="1">
    <fontspec id="0" size="18" family="WarnockPro-Regular"/>
    <fontspec id="1" size="18" family="WarnockPro-It"/>
    <text top="100" left="74" width="108" font="0">As set out in</text>
    <text top="121" left="74" width="200" font="1">The example decision</text>
    <text top="141" left="74" width="300" font="0">(C-12/20), the applicant must act.</text>
    <text top="194" left="74" width="108" font="1">The first part</text>
    <text top="214" left="74" width="40" font="0">(a)</text>
    </page>'''
    us, kinds, labels = C.layout(d, [[1, 0, len(d)]], C.print_titles(xml))
    assert [t for i, (_, _, t) in enumerate(us) if kinds[i][1] == 'heading'] == ['Judgment', 'The first part']
    assert us[next(iter(labels))][2] == '1\nAs set out in\nThe example decision\n(C-12/20), the applicant must act.'


def test_cellar_prose_pitch_includes_mixed_runs():
    from courts_repo import rules_cellar as C
    xml = '''<page number="1">
    <fontspec id="0" size="18" family="WarnockPro-Regular"/>
    <fontspec id="1" size="18" family="WarnockPro-It"/>
    <text top="100" left="74" width="90" font="1">Example</text>
    <text top="100" left="164" width="220" font="0">, paragraph 4, and</text>
    <text top="120" left="74" width="125" font="1">Later example</text>
    <text top="140" left="74" width="90" font="1">decision</text>
    <text top="140" left="164" width="220" font="0"> (C-42/21).</text>
    </page>'''
    assert (1, 'Laterexample') not in C.print_titles(xml)
