from compiler.frontends.repoact.adapter import layout


def test_division_and_article_each_have_one_title():
    cs = layout('YÖNETMELİK\nMADDE 1 – A.\nİKİNCİ BÖLÜM\nSon Hükümler\nÖdenek\nMADDE 2 – B.')[4]
    assert cs[-1]['a'] == 4 and cs[-2]['b'] == 2
    assert cs[-1]['context'] == ['chap:1']


def test_heading_is_emitted_under_division():
    from compiler.tests.repoact.test_repoact import rec, bundle, all_pass
    data = 'YÖNETMELİK\nMADDE 1 – A.\nİKİNCİ BÖLÜM\nSon Hükümler\nÖdenek\nMADDE 2 – B.'.encode()
    tree, _ = bundle([(rec('tr'), data)])
    all_pass(tree)
    spans = {(n['kind'], data[a:b].decode()): n for n in tree.rows('node') for _, a, b, _ in n['segments']}
    heading = spans['heading', 'İKİNCİ BÖLÜM\nSon Hükümler']
    assert heading['parent_key'] == spans['provision', 'Ödenek\nMADDE 2 – B.']['parent_key']
