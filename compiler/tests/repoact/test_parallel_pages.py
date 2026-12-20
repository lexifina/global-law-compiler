"""Two distinct printed versos separated by page boundaries."""
import pytest

from .test_shared_boundaries import _nodes


PAIR = ' ' * 34 + '597\n\f598\n\f'


@pytest.mark.parametrize('after', ['', '      CHAPTER 42                   CHAPITRE 42\nTitle'])
def test_empty_verso(after):
    rows, _ = _nodes('Body.\n' + PAIR + after, 's:ca-mb')
    assert rows[0][1] == 'Body.'
    assert rows[1][0]['kind'] == 'furniture' and rows[1][1] == PAIR.strip()
    if after:
        assert rows[2][1] == after.strip()


@pytest.mark.parametrize('body', [PAIR.replace('\f', '\n'), PAIR.replace('598', '599'),
                                  PAIR.strip(), PAIR + 'An amount.'])
def test_number_column(body):
    rows, _ = _nodes('Body.\n' + body, 's:ca-mb')
    assert len(rows) == 1 and body.strip() in rows[0][1]
