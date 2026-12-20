"""Only complete, independently captioned supplementary articles form a series."""
from compiler.tests.gazette.test_adapter import bundle, rec, all_pass
from compiler.tests.gazette.test_absorption import rows


PREFIX = '条 例\n条例の一部を改正する条例\n第７条中「甲」を「乙」に改める。'
CAPTION = '附 則'
FIRST = '（施行期日）\n第１条 この条例は、公布の日から施行する。'
SECOND = '（経過措置）\n第２条 この条例の施行の際は、なお従前の例による。'
S = '\n\n'.join([PREFIX, CAPTION, FIRST, SECOND])


def test_captions_follow_their_supplementary_labels():
    assert rows(S) == [('provision', PREFIX), ('heading', CAPTION), ('provision', FIRST), ('provision', SECOND)]
    b, _ = bundle([(rec('supplement'), S.encode())])
    all_pass(b)
    assert [n.get('label_raw') for n in b.rows('node') if n['kind'] == 'provision'] == [None, '第１条', '第２条']


def test_no_incomplete_series_or_amending_reference():
    for text in (S.replace('第２条', '第４条'), S.replace(CAPTION, '附則第２条を削る。'),
                 S.replace('第２条', '第１条'), S.replace('（経過措置）', '第８条を削る。\n（経過措置）')):
        assert rows(text) == [('provision', text)]
