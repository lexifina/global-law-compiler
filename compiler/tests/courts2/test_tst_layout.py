"""Mixed-layout TST paragraphs, boundaries in byte space and headings."""
from compiler.frontends.courts2 import common as c, rules_br_tst as br


def layout(body):
    raw = ('A C Ó R D Ã O\n\nResumo.\n\nVistos, relatados os autos.\n\nÉ o relatório.\n\n'
           'V O T O\n' + body + '\nISTO\nPOSTO\nACORDAM\nos Ministros do Tribunal.\n'
           'Brasília, 16 de maio de 2020.\nFirmado por assinatura digital').encode()
    us = c.units(raw, br.mode(raw))
    labels = br.classify(us, raw, {})['labels']
    assert all(raw[a:b] == s.encode() for a, b, s in us)
    assert b''.join(raw.split()) == b''.join(b''.join(raw[a:b].split()) for a, b, _ in us)
    return {s: lab for (_, _, s), lab in zip(us, labels, strict=True)}


def test_voting_and_panel():
    d = layout('O pedido foi\nformulado.\nIII - DISPOSITIVO\nAnte o exposto, decido.')
    assert d['O pedido foi\nformulado.'] == ('reasoning', 'paragraph')
    assert d['III - DISPOSITIVO'] == d['ISTO\nPOSTO'] == ('operative_part', 'heading')
    assert d['Ante o exposto, decido.'] == ('operative_part', 'paragraph')
    assert d['ACORDAM\nos Ministros do Tribunal.'] == ('operative_part', 'paragraph')
    assert d['Brasília, 16 de maio de 2020.'] == ('operative_part', 'signature')


def test_not_a_heading():
    d = layout('No julgamento do processo\n\nTST-RR-123\n\nSTF\n\nDEJT 29.10.2020).\n\n'
               'As partes\n\nEMPRESA S.A.\n\ne outras.\n\n“CONCLUSÃO\nCita-se.”')
    assert [s for s, lab in d.items() if lab == ('reasoning', 'heading')] == ['V O T O']


def test_topic_continuation_and_resume():
    d = layout('JUÍZO DE\nRETRATAÇÃO EXERCIDO\nConclusos.\nAnte o exposto, indefiro.\n'
               'II – ADMISSIBILIDADE\nEstão presentes os requisitos.')
    assert d['JUÍZO DE\nRETRATAÇÃO EXERCIDO'] == ('reasoning', 'heading')
    assert d['Ante o exposto, indefiro.'] == ('reasoning', 'paragraph')
    assert d['II – ADMISSIBILIDADE'] == ('reasoning', 'heading')


def test_wrapped_public_body_topic():
    t = 'ADMINISTRAÇÃO PÚBLICA. RESPONSABILIDADE\nSUBSIDIÁRIA. JUÍZO DE\nRETRATAÇÃO EXERCIDO'
    assert layout('Defiro.\n' + t + '\nEis o teor:')[t] == ('reasoning', 'heading')
