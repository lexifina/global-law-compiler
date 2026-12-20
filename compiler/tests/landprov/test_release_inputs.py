"""Retrieval timestamps and Japanese supplementary extract points."""
from compiler.frontends.landprov import adapter, units


def test_retrieval_fraction_bound():
    stem = '2024-02-29T00:00:00.'
    nine = stem + '123456789Z'
    assert units.utc(nine) == nine
    assert units.utc(stem + '1234567890Z') is None


def test_omitted_points_and_grid_do_not_extend_supplement():
    data = ('第1条 目的\n附則\n１ この条例は公布の日から施行する。\n'
            '２から４まで （省略）\n（経過措置）\n５ 前項の規定を準用する。\n'
            '６\n８７\n５１\n９ この条例施行の際にした申請は有効とする。\n').encode()
    result = adapter.build_act({'unit': 'l:jp-example'}, {'act_id': 'a', 'corpus_path': 'a'},
                               {'c057RG00000123.md': data})
    assert [n.get('label_raw') for n in result['node'] if n['kind'] == 'provision'] == [
        '第1条', '１', '５', '９']
