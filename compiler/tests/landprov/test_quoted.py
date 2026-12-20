from compiler.frontends.landprov.adapter import split_points


def test_quoted_articles():
    lines = ['# Article 1', 'Add the following:', "'(t)", 'Article 13 shall read as follows:',
             "The Member's duty ends.'", '# Article 2']
    assert split_points(lines, ['art:1'], set()) == [(5, ('art:2', 'Article 2'))]


def test_quoted_points():
    lines = ['1. Izdarīt šādā redakcijā:', '"2. Lai', '3. Teksts."', '2. Atzīt']
    assert split_points(lines, ['pt:1'], set()) == [(3, ('pt:2', '2.'))]


def test_unpaired_quote_not_a_boundary():
    lines = ['Article 1', 'Text:', '"Incomplete', 'Article 2']
    assert split_points(lines, ['art:1'], set()) == [(3, ('art:2', 'Article 2'))]
