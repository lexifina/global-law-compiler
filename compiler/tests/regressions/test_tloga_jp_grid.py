"""FLAG-10340. Flattened table values do not continue a supplement's numbering."""
import pytest

pytest.importorskip('pyarrow')
from compiler.frontends.landprov import adapter


def parse(tail):
    source = ('第1条 目的\n附則\n1 この条例は公布の日から施行する。\n'
              '2 前項の規定による。\n' + tail).encode()
    rows = adapter.build_act(
        {'unit': 'l:jp-example'}, {'act_id': 'a', 'corpus_path': 'a'},
        {'c057RG00000123.md': source})
    labels = []
    for node in rows['node']:
        if node['kind'] == 'provision':
            labels.append(node.get('label_raw'))
    return labels


def test_real_sequence():
    assert parse('3 前項の規定を準用する。\n') == ['第1条', '1', '2', '3']


@pytest.mark.xfail(reason='FLAG-10340: numeric columns produce pt addresses',
                   raises=AssertionError, strict=False)
@pytest.mark.parametrize('grid', ['3\n87\n51\n4\n88\n52\n', '３\n８７\n５１\n４\n８８\n５２\n'])
def test_table_not_provisions(grid):
    assert [x for x in parse(grid) if x] == ['第1条', '1', '2']


@pytest.mark.parametrize('number', ['3', '３'])
def test_prose_before_grid(number):
    # A cross-reference with digits is prose, including before a table.
    tail = f'{number} 前{number}項の規定を準用する。\n4\n88\n52\n5\n89\n53\n'
    assert [x for x in parse(tail) if x] == ['第1条', '1', '2', number]


@pytest.mark.xfail(reason='FLAG-10341: supplemental extracts skip point numbers',
                   raises=AssertionError, strict=False)
@pytest.mark.parametrize(('last', 'body'), [
    ('3', '3　第2条の規定による改正後の条例は施行日から適用する。'),
    ('５', '（経過措置）\n２から４まで （省略）\n５ この条例施行の際にした申請は有効とする。'),
    ('９', '（経過処置）\n９ 平成12年４月１日前に納付した手数料は返還しない。'),
])
def test_supplement_extract(last, body):
    source = ('第1条 目的\n附則\n1 この条例は公布の日から施行する。\n'
              + body + '\n').encode()
    rows = adapter.build_act(
        {'unit': 'l:jp-example'}, {'act_id': 'a', 'corpus_path': 'a'},
        {'c057RG00000123.md': source})
    labels = [n.get('label_raw') for n in rows['node'] if n['kind'] == 'provision']
    assert labels.count(last) == 1


@pytest.mark.xfail(reason='FLAG-10352: numbered amendment resumes after supplementary grid',
                   raises=AssertionError, strict=False)
def test_supplement_returns_after_table():
    tail = ('附則別表第６\n区分\n割合\n3\n70\n4\n60\n'
            '（職員の分限に関する条例の一部改正）\n'
            '10 職員の分限に関する条例の一部を次のように改正する。\n'
            '第５条第２項を次のように改める。\n２ 休職期間中の給与は別に定める。\n')
    assert [x for x in parse(tail) if x] == ['第1条', '1', '2', '10']
