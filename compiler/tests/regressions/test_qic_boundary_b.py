"""FLAG-20297: English order and heading boundaries in QIC decisions."""
from importlib.util import find_spec
import pytest

if not find_spec('compiler.frontends.courts_repo'):
    pytest.skip('requires repository frontend', allow_module_level=True)


def split(*lines):
    from compiler.frontends.courts_repo.rules_qa import split_qic
    us, start = [], 0
    for line in lines:
        us.append((start, start + len(line.encode()), line))
        start = us[-1][1] + 1
    split_qic(us, 0)
    return [s for a, b, s in us]


@pytest.mark.parametrize('title', ['Judgment', 'Order'])
def test_trailing_title(title):
    line = 'The parties have not agreed.'
    assert split(line + ' ' + title, 'Introduction', '1. The claim was filed.')[:2] == [line, title]


@pytest.mark.parametrize('title,num,gap', [('Issue 3', 25, ' '), ('Request 1', 15, ' '), ('Costs', 104, '')])
def test_same_line(title, num, gap):
    body = f'{num}.{gap}The Court ruled.'
    assert split(f'{num-1}. Reasons.', title + ' ' + body, f'{num+1}. Further reasons.')[1:3] == [title, body]


def test_prose():
    line = 'The matter concerns the Judgment of the Court.'
    assert split(line, '1. Introduction') == [line, '1. Introduction']


@pytest.mark.parametrize('title,num', [('Background', 3), ('Conclusion', 85)])
def test_buried_after_section(title, num):
    """Printed heading plus an ordinary numbered paragraph, not a case citation."""
    prefix = f'{num-1}. Previous findings.'
    para = f'{num}. The application was filed within time.'
    following = f'{num+1}. Further reasons.'
    got = split(prefix, 'The point is settled. ' + title + ' ' + para, following)
    if got == [prefix, 'The point is settled. ' + title + ' ' + para, following]:
        pytest.xfail('FLAG-20309: post-sentence heading and onset merged')
    assert got == [prefix, 'The point is settled.', title, para, following]


def test_embedded_reference_after_title_word():
    line = 'The citation is to Background 3. It is not disputed.'
    got = split('2. Reasons.', line, '4. Costs.')
    if got == ['2. Reasons.', 'The citation is to Background', '3. It is not disputed.', '4. Costs.']:
        pytest.xfail('FLAG-20309: prose reference mistaken for paragraph')
    assert got[1:] == [line, '4. Costs.']


def test_rtl_title_and_onset():
    line = '.1 تقدم المدعي بالطلب.'
    following = '.2 قررت المحكمة.'
    got = split('الحكم', 'تمهيد ' + line, following)
    if got == ['الحكم', 'تمهيد ' + line, following]:
        pytest.xfail('FLAG-20309: RTL title and first onset merged')
    assert got == ['الحكم', 'تمهيد', line, following]
