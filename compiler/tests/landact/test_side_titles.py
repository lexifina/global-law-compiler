"""Gazette Parts with the regulation captions printed in alternating margins."""
import pytest
from .test_approved_annex import tree


TEXT = '''B 1
EXAMPLE REGULATIONS, 2020
ARRANGEMENT OF REGULATIONS
Regulation
PART I—APPLICATION
1. Scope of the Regulations.
2. General powers.
B 2
PART II—CLOSING
3. Citation.
SCHEDULE
B 3
S. I. No. 1 of 2020
EXAMPLE REGULATIONS, 2020
In exercise of the powers conferred by law the Authority
hereby makes the following Regulations—
PART I—APPLICATION
{:<84}Scope of the
{:<84}Regulations.
B 4
               across the territory.
General             2—(1) The Authority may approve
powers.         requests under Section 60.
PART II—CLOSING
Citation.           3. These Regulations may be cited as the Example Regulations.
MADE at the office.
AUTHORITY
Executive Vice-Chairman
B 5
FORM 1
APPLICATION
B 6
FORM 2
DECISION
B 7
Extraordinary
Federal Republic of Nigeria
Official Gazette
'''.format('     1.—(1) These Regulations apply to all', 'public authorities')


def test_parts_and_columns():
    nodes = tree(TEXT, '2:ng-example')
    buf = ('---\ntitle: Orden\n---\n\n'+TEXT).encode()

    def rendered(n):
        return ' '.join(buf[a:b].decode() for _, a, b, _ in n['segments'])

    def of(k):
        return [n for n in nodes if n['kind'] == k]

    p = of('provision')
    assert [n.get('label_raw') for n in p] == ['1.', '2', '3.']
    assert [n['ext']['path'] for n in p] == [['reg:1'], ['reg:2'], ['reg:3']]
    assert len(of('division')) == 2
    assert [n['label_raw'] for n in of('annex')] == ['FORM 1', 'FORM 2']
    assert len([n for n in of('note') if n['ext']['role']=='contents']) == 2
    assert len([n for n in of('furniture') if n['ext'].get('role')=='folio']) == 7
    assert [rendered(n) for n in of('heading') if n.get('ext', {}).get('role')=='caption'] == [
        'Scope of the Regulations.', 'General powers.', 'Citation.']
    assert 'Scope' not in rendered(p[0]) and 'territory' in rendered(p[0])
    assert 'B 4' not in rendered(p[0]) and '2—(1)' in rendered(p[1])
    assert 'General' not in rendered(p[1]) and '60.' in rendered(p[1])
    assert 'MADE at' not in rendered(p[2])
    assert 'Official Gazette' not in rendered(of('annex')[-1])


@pytest.mark.parametrize('old,new', [
    ('B 4','B 5'), ('2—(1)', '3—(1)'), ('FORM 2','FORM 4'), ('hereby makes','quotes'),
    ('ARRANGEMENT', 'TABLE'), ('PART II—','PART III—'), ('General powers.', 'General duties.'),
    ('Executive Vice-Chairman',''), ('MADE at', 'Quoted at'), ('powers.         ', '                '),
    ('Official Gazette',''), ('2—(1)', '2'), ('Scope of the\n', 'Scope of this\n'),
])
def test_requires_full_series(old, new):
    from compiler.frontends.landact.side_titles import regulations
    assert old in TEXT
    assert not regulations(TEXT.replace(old,new).splitlines(), 0)


def test_caption_words_are_not_enacted_words():
    from .test_corekeys import build, rec

    def expressions(s):
        b, _ = build([(rec('a', unit='2:ng-example'), s.encode())])
        return [r['pexpr'] for r in b.rows('occurrence')]

    keys = expressions(TEXT)
    assert len(keys) == 3
    assert keys == expressions(TEXT.replace('General', 'Special').replace('Scope', 'Basis'))
    assert keys[1] != expressions(TEXT.replace('may approve', 'shall approve'))[1]
    assert keys[0] != expressions(TEXT.replace('across the territory', 'in this area'))[0]


@pytest.mark.parametrize('extra', ['PART III—FURTHER MATTERS', '4. New regulation.', 'FORM 3'])
def test_unexpected_body_display(extra):
    from compiler.frontends.landact.side_titles import regulations
    assert not regulations(TEXT.replace('B 4', extra+'\nB 4').splitlines(), 0)
