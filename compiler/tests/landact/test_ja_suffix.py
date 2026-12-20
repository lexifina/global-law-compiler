from compiler.tests.landact.test_adapter import bundle, rec


def test_printed_branch_numbers():
    text = ('# 条例\n\n## 第81条の7\n　例。\n（委任）\n## 第81条の８の二\n　例。\n'
            '第81条の7中「例」とある。\n## 第82条\n　例。\n')
    b, _ = bundle([(rec('branch', unit='l:jp-example'), text.encode())])
    assert [(n['ext']['path'], n['label_raw']) for n in b.rows('node') if n['kind'] == 'provision'] == [
        (['art:81-7'], '第81条の7'), (['art:81-8-2'], '第81条の８の二'), (['art:82'], '第82条')]
