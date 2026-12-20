"""A Part designation following the caption belongs to this TITLE only."""
from compiler.tests.fmx.test_adapter import _build


def _parts(*titles):
    xml = ''.join(f'<GR.SEQ><TITLE>{t}</TITLE><P>Part C</P></GR.SEQ>' for t in titles)
    tree, _ = _build(f'<ACT>{xml}</ACT>'.encode())
    return [n.get('label_raw') for n in tree.rows('node') if n['kind'] == 'division']


def test_part_designation_follows_caption():
    assert _parts(
        '<TI><P>Équipement</P><P>Part A</P></TI>',
        '<TI><P>Part B goods</P></TI><STI><P>Part B</P></STI>',
        '<TI><P>Requirements</P></TI><STI><P><HT TYPE="BOLD">[PART-CC]</HT></P></STI>',
        '<TI><P>Requirements</P><P><HT TYPE="BOLD">[PART-ARA]</HT></P></TI>',
        '<TI><P>GUIDELINES</P><P><HT TYPE="BOLD">PART II OF THE INTEGRATED GUIDELINES</HT></P></TI>',
    ) == ['Part A', 'Part B', '[PART-CC]', '[PART-ARA]', 'PART II']


def test_part_designation_not_inferred_from_nested_note_or_reference():
    assert _parts(
        '<TI><P>Scope<NOTE><P>Part B</P></NOTE></P></TI>',
        '<TI><P>Scope</P><P>Part B referred to above</P></TI>',
        '<TI><P>Scope</P><P>28.11.2008</P></TI>',
        '<TI><P>Scope</P></TI>',
        '<TI><P>Part A</P><P>Part B</P></TI>',
    ) == [None, None, None, None, 'Part A']
