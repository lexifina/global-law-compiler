from compiler.tests.landact.test_adapter import bundle, rec


def test_printed_deletion_groups():
    text = ('# 条例\n\n## 第13条\n　例。\n第14条から第17条まで　削除\n'
            '## 第18条\n　例。\n第19条及び第20条　削除\n## 第21条\n　例。\n')
    b, _ = bundle([(rec('group', line_shim='ja'), text.encode())])
    arts = [n for n in b.rows('node') if n['kind'] == 'provision']
    assert len(arts) == 5
    assert [n['label_raw'] for n in arts if n.get('state_printed') == 'repealed_marker'] == [
        '第14条から第17条まで', '第19条及び第20条']
