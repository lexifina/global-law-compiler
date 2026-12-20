"""IN (FX10, review ruling 18 Dec 12:16Z): a margin letter (A-H) of the Supreme Court Reports printed at the
start of a text line is page furniture; the paragraph keeps its sentence, one segment per piece around the letter."""
from compiler.frontends.courts import adapter, ident


def emit(tmp_path, text):
    out = {}
    row = dict(decision_id='doc', source='snapshot commit ' + 'a' * 40)
    raw = ('# Supreme Court of India, CIVIL APPEAL No. 1/2019, 2019-10-15\n\n' + text).encode()
    adapter.emit(out, 'in-sc', row, 'doc.txt', raw, ident.Minter(str(tmp_path / 'r')), 'test')
    return raw, [n for n in out['node'] if n['segments'][0][1] > 0]


BODY = ('CIVIL APPELLATE JURISDICTION : Civil Appeal No. 1 of 2019.\nA. Advocate for the Appellant.\n'
        'The Judgment of the Court was delivered by\nUDAY UMESH LALIT, J.\n')


def pieces(raw, n):
    return [raw[a:b].decode() for _, a, b, *_ in n['segments']]


def test_glued_letter_is_furniture_and_the_paragraph_continues(tmp_path):
    raw, nodes = emit(tmp_path, BODY + '1. The assessee appeared in the year 1991 provided they\n'
                                       'G filed their willingness within two months from the date of\n'
                                       'H the notice.\n')
    para = [n for n in nodes if n['kind'] == 'paragraph' and raw[n['segments'][0][1]:].startswith(b'1. The')]
    assert len(para) == 1 and len(para[0]['segments']) == 3
    assert ''.join(pieces(raw, para[0])).replace('\n', ' ').split() == \
        '1. The assessee appeared in the year 1991 provided they filed their willingness within two months from the date of the notice.'.split()
    furn = [pieces(raw, n)[0] for n in nodes if n['kind'] == 'furniture']
    assert 'G' in furn and 'H' in furn


def test_article_a_after_a_finished_sentence_stays_text(tmp_path):
    raw, nodes = emit(tmp_path, BODY + '1. The appeal fails.\nA consideration of the passages shows it.\n'
                                       '2. It was argued that the order is\nA to be set aside.\n')
    text = [''.join(pieces(raw, n)) for n in nodes if n['kind'] == 'paragraph']
    assert any('A consideration of the passages' in t for t in text)
    assert not any('A to be set aside' in t for t in text)
    assert any(t.startswith('2. It was argued') and t.endswith('to be set aside.') for t in text)


def test_margin_letter_before_a_numbered_paragraph_opens_it(tmp_path):
    raw, nodes = emit(tmp_path, BODY + '4. The declarations were filed under Rule 173C also.\n'
                                       'D 5. The actual value on which the duty is paid is disputed.\n')
    paras = {n.get('label_raw'): ''.join(pieces(raw, n)) for n in nodes if n['kind'] == 'paragraph'}
    assert paras.get('5.', '').startswith('5. The actual value')
    assert 'D' in [''.join(pieces(raw, n)) for n in nodes if n['kind'] == 'furniture']


def test_margin_letter_at_a_line_end_is_furniture_but_schedule_b_is_text(tmp_path):
    raw, nodes = emit(tmp_path, BODY + '1. The cheque was not received because it was received by the D\n'
                                       'company formed with the object of collecting it under Schedule B\n'
                                       'of the Act.\n')
    para = [n for n in nodes if n['kind'] == 'paragraph' and raw[n['segments'][0][1]:].startswith(b'1. The cheque')]
    text = ''.join(pieces(raw, para[0]))
    assert 'by the \ncompany' in text.replace('the D\n', 'the \n') and ' D\n' not in text
    assert 'Schedule B' in text
    assert 'D' in [''.join(pieces(raw, n)) for n in nodes if n['kind'] == 'furniture']
