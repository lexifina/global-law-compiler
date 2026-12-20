"""Brazil (FX1, 18 Dec 2026): the next article printed as a plain line, closing matter at the end of the last
article, and quoted new wording under its own article heading. Excerpts shaped on held BR documents."""
import pytest
from .test_ordinals import read

U = 'l:br-example'


def provisions(body):
    return [(l, t) for k, l, t in read(U, body) if k == 'provision']


def furniture(body):
    return [t for k, _, t in read(U, body) if k == 'furniture']


HEAD = 'O PREFEITO MUNICIPAL, no uso de suas atribuições,\n\nDECRETA:\n\n'
A9 = '## Art. 9\nArt. 9º Os prazos serão contados em dias úteis.'


@pytest.mark.parametrize('line,label', [
    ('Art. 10 - A despesa correrá por conta do orçamento vigente.', 'Art. 10'),       # cardinal from 10 on
    ('Art.10Para fins de comprovação, o documento fiscal será exigido.', 'Art.10'),   # glued (timbo 2025/7810)
    ('Art. 10ºO empreendedor é responsável pela execução.', 'Art. 10'),              # glued after the sign
])
def test_next_article_as_plain_line(line, label):
    body = HEAD + A9 + '\n\n' + line + '\n\n## Art. 11\nArt. 11. Este Decreto entra em vigor na data de sua publicação.'
    labels = [l for l, _ in provisions(body)]
    assert labels[0] == 'Art. 9' and labels[1].startswith(label) and labels[2:] == ['Art. 11']


def test_last_article_run():
    body = HEAD + A9 + '\n\nArt. 10 Este Decreto entra em vigor na data de sua publicação.'
    assert [l for l, _ in provisions(body)] == ['Art. 9', 'Art. 10']


@pytest.mark.parametrize('line', [
    'Art. 10 da Lei nº 1.234, de 2001, aplica-se a este caso.',          # a reference read on in lower case
])
def test_not_the_next_article(line):
    body = HEAD + A9 + '\n\n' + line + '\n\n## Art. 10\nArt. 10. Este Decreto entra em vigor na data de sua publicação.'
    assert [l for l, _ in provisions(body)] == ['Art. 9', 'Art. 10']


END = '## Art. 2\nArt. 2º Este Decreto entra em vigor na data de sua publicação.'


@pytest.mark.parametrize('closing', [
    'Porto Belo - SC, aos 28 dias do mês de abril de 2016.\n\nEVALDO JOSÉ GUERREIRO FILHO\n\nPrefeito de Porto Belo',
    'Assembléia Legislativa do Estado de Pernambuco, em 11 de outubro de 1979.\n\nANTÔNIO CORRÊA DE OLIVEIRA\n\nPresidente',
    'Centro Administrativo Municipal de Concórdia.\n\nJOÃO GIRARDI\n\nPrefeito Municipal',
    'Herval d’Oeste (SC), 18 de setembro de 2025.\n\nFULANO DE TAL\n\nPrefeito Municipal',
    'Goiânia, 4 de abril de 2024. ROGÉRIO CRUZ Prefeito de Goiânia\n\nAvenida do Cerrado, 999 - Paço Municipal',
])
def test_closing_after_last_article(closing):
    body = HEAD + '## Art. 1\nArt. 1º Fica nomeada a servidora para o cargo.\n\n' + END + '\n\n' + closing
    rows = provisions(body)
    assert rows[-1][1].rstrip().endswith('na data de sua publicação.')
    assert furniture(body) and furniture(body)[-1].startswith(closing.split('\n')[0])


def test_cross_reference_line_is_not_closing():
    tail = 'Art. 3º Revoga-se o Decreto nº 43.030, de 12 de janeiro de 2016.\n\nJOSÉ DA SILVA\n\nPrefeito Municipal'
    body = HEAD + '## Art. 1\nArt. 1º Fica nomeada a servidora para o cargo.\n\n' + END + '\n\n' + tail
    assert not any('Revoga-se' in t for t in furniture(body))


def test_operand_under_its_own_heading_folds():
    """rio-dos-cedros LC 2019/304: '## Art. 18' quoted after the instruction is not a provision of the act."""
    body = ('Faz saber que a Câmara Municipal aprovou e eu sanciono a seguinte Lei Complementar:\n\n'
            '## Art.1\nArt.1º - O inciso II do artigo 18 da Lei Complementar nº 269, de 26 de agosto de 2015, '
            'passa a vigorar com a seguinte redação:\n\n## Art. 18\nArt. 18 . [...]\n\nII - licença ambiental prévia.\n\n'
            '## Art.2\nArt.2º. Esta Lei Complementar entra em vigor na data de sua publicação.')
    assert [l for l, _ in provisions(body)] == ['Art.1', 'Art.2']
