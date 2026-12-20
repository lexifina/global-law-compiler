from compiler.frontends.repoact.adapter import layout


def test_finnish_preposed_captions():
    cs = layout('1/1988 Asetus asiasta\n\nEsittelystä säädetään:\n\nYleissäännös\n\n### 1 §\n\n'
                'A.\n\nHakemus ja päätös\n\n### 2 §\n\nB.\n\n### 3 §\n\nC.')[4]
    assert [c['a'] for c in cs] == [0, 4, 10, 16]
    assert [c['path'] for c in cs[1:]] == [['par:1'], ['par:2'], ['par:3']]
