"""US Federal Register units (2:us-fr-*): preamble headings, the authority block a direction sets out, part
labels, a printed part's contents and authority, and discussion before the List of Subjects (FX3)."""
from compiler.tests.gazette.test_adapter import all_pass, bundle, rec
from compiler.frontends.gazette.adapter import as_text

US = '2:us-fr-r9'
HEAD = ('# Safety Zone; Example Bay\n\nDEPARTMENT OF HOMELAND SECURITY\n\nCoast Guard\n\n33 CFR Part 165\n\n'
        '## AGENCY:\n\nCoast Guard, DHS.\n\n## ACTION:\n\nFinal rule.\n\n## SUMMARY:\n\nThe Coast Guard sets a zone.\n\n'
        '## SUPPLEMENTARY INFORMATION:\n\n## Background\n\nThe zone protects vessels.\n\n'
        'Paragraph (c) of § 165.1 describes the area that the zone covers.\n\n'
        'Paragraph (d) of § 165.1 sets forth the times when the zone is enforced.\n\n'
        '## Regulatory Analyses\n\nNone apply.\n\n'
        '## List of Subjects in 33 CFR Part 165\n\nHarbors, Waterways.\n\n'
        'For the reasons discussed in the preamble, the Coast Guard amends 33 CFR part 165 as follows:\n\n')
PART = '## PART 165—REGULATED NAVIGATION AREAS\n\n'
AUTH = ('1. The authority citation for part 165 continues to read as follows:\n\n'
        '## Authority:\n\n46 U.S.C. 70034.\n\n')
SECTION = ('2. Add § 165.T01 to read as follows:\n\n**§ 165.T01**\n\n**Safety Zone; Example Bay.**\n\n'
           '(a) Location. The waters of Example Bay.\n\n')
FILED = '[FR Doc. 2024-01000 Filed 1-1-24; 8:45 am]\n'
TOC = ('## PART 309—DEBT COLLECTION\n\n## Subpart A—General Provisions\n\n**309.1**\n\n**General purpose.**\n\n'
       '**309.2**\n\n**Scope.**\n\n## Subpart B—Collection Actions\n\n**309.3**\n\n**Application.**\n\n'
       '## Authority:\n\n31 U.S.C. 3701.\n\n## Subpart A—General Provisions\n\n'
       '**§ 309.1**\n\n**General purpose.**\n\nThis part sets out procedures.\n\n'
       '**§ 309.2**\n\n**Scope.**\n\nThis part applies to debts.\n\n'
       '## Subpart B—Collection Actions\n\n**§ 309.3**\n\n**Application.**\n\nPeace Corps collects debts.\n\n')


def nodes(text, unit=US):
    data = text.encode()
    b, _ = bundle([(rec('sample', unit=unit), data)])
    all_pass(b)
    data = as_text(data)
    by = {n['node_key']: n for n in b.rows('node')}
    out = []
    for n in b.rows('node'):
        p = by.get(n['parent_key'])
        out.append((n['kind'], data[n['segments'][0][1]:n['segments'][0][2]].decode(), n.get('label_raw'),
                    (n.get('ext') or {}).get('role'), p['kind'] if p else None))
    return out


def test_preamble_headings_are_headings():
    out = nodes(HEAD + PART + AUTH + SECTION + FILED)
    heads = [t for k, t, *_ in out if k == 'heading']
    for h in ('## AGENCY:', '## ACTION:', '## SUMMARY:', '## Background', '## Regulatory Analyses'):
        assert h in heads
    pre = [t for k, t, *_ in out if k == 'preamble']
    assert 'Coast Guard, DHS.' in pre and 'The zone protects vessels.' in ' '.join(pre)
    assert not any('\n## ' in t or t.startswith('## ') for t in pre)


def test_discussion_paragraph_before_list_of_subjects_is_preamble():
    out = nodes(HEAD + PART + AUTH + SECTION + FILED)
    assert not any(k == 'provision' and 'Paragraph (c) of § 165.1' in t for k, t, *_ in out)
    assert any(k == 'preamble' and 'Paragraph (c) of § 165.1' in t for k, t, *_ in out)
    assert not any(lab and lab.startswith('Paragraph') for k, t, lab, *_ in out)


def test_authority_block_is_quoted_by_its_direction():
    out = nodes(HEAD + PART + AUTH + SECTION + FILED)
    assert ('provision', '1. The authority citation for part 165 continues to read as follows:') in [(k, t) for k, t, *_ in out]
    assert ('quote', '## Authority:\n\n46 U.S.C. 70034.') in [(k, t) for k, t, *_ in out]


def test_part_division_carries_its_printed_label():
    out = nodes(HEAD + PART + AUTH + SECTION + FILED)
    assert any(k == 'division' and lab == 'PART 165' for k, t, lab, *_ in out)


def test_printed_part_contents_and_authority_inside_the_part():
    out = nodes(HEAD.replace('33 CFR part 165', '22 CFR part 309') + TOC + FILED)
    notes = [(t.split('\n')[0], role, par) for k, t, lab, role, par in out if k == 'note']
    assert ('## Subpart A—General Provisions', 'contents', 'division') in notes
    assert ('## Authority:', 'authority', 'division') in notes
    assert any(k == 'division' and lab == 'PART 309' for k, t, lab, *_ in out)
    provs = [(lab, t) for k, t, lab, *_ in out if k == 'provision']
    assert [lab for lab, _ in provs] == ['§ 309.1', '§ 309.2', '§ 309.3']
    assert not any('**309.2**' in t for _, t in provs)


def test_other_units_unchanged():
    text = HEAD + PART + AUTH + SECTION + FILED
    out = nodes(text, unit='2:test')
    assert not any(k == 'quote' and t.startswith('## Authority:') for k, t, *_ in out)
    assert not any(k == 'division' and lab for k, t, lab, *_ in out)
