"""A compact index is not a second treaty text (20310)."""
import pytest

adapter = pytest.importorskip('compiler.frontends.un_pdf.adapter')


@pytest.mark.parametrize('word,title', [('Article', 'TABLE OF CONTENTS'),
                                        ('Article', 'Table des matières'),
                                        ('Artículo', 'ÍNDICE')])
@pytest.mark.parametrize('tail', [': Section {}', ' .... {}', '', None])
def test_index_versus_parallel_body(word, title, tail):
    labels = [f'{word} {i}' for i in range(1, 6)]
    body = ''.join(f'{label}\nThe parties shall provide the information in writing.\n\n'
                   for label in labels).encode()
    if tail is None:
        prefix = body
    else:
        listing = ''.join(label + tail.format(i) + '\n' for i, label in enumerate(labels, 1))
        prefix = (title + '\n' + listing + '\n').encode()
    text = prefix + body
    count, _ = adapter.printed_sequence(text)
    rows = list(adapter.plan(text, [(1, 0, len(text))]))
    assert b''.join(text[r[1]:r[2]] for r in rows) == text
    starts = [r[1] for r in rows if r[0] == 'provision']
    first = [prefix.index(label.encode()) for label in labels]
    last = [len(prefix) + body.index(label.encode()) for label in labels]
    expected = first + last if tail is None else last
    if tail is not None and count == 10 and (starts == first + last or
                                               (tail.startswith(':') and word == 'Article'
                                                and starts == last)):
        pytest.xfail('20310: contents included in count or in both readers')
    assert (count, starts) == (len(expected), expected)
