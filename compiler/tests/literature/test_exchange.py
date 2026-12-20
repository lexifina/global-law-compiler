"""AKN Part 1 generic named hierarchy: preserve distinctions below annexes."""
from compiler.frontends.clml import adapter


def test_annex_order_and_reference_scope():
    xml = b'''<Legislation><Secondary><Schedules><Schedule>
    <Number>1</Number><ScheduleBody><Part><Title>A</Title>
    <Chapter><Title>B</Title><P1><Pnumber>1</Pnumber><P1para><Text>
    <InternalLink Ref="other">See below</InternalLink>
    </Text></P1para></P1></Chapter></Part></ScheduleBody>
    </Schedule></Schedules></Secondary></Legislation>'''
    _, root, els, ext, _, _ = adapter.parse(xml)
    link, = adapter.citations(els, ext)
    assert link.attrs['Ref'] == 'other'
    s, t = ext[link.i]
    node = adapter.deepest(root, s, t)

    def path(n):
        if n.el is not None:
            yield n.kind, els[n.el].name
        if n is not node:
            child, = [c for c in n.children if c.s <= s and c.e >= t]
            yield from path(child)

    assert [(k, name) for k, name in path(root)
            if k in ('annex', 'division', 'provision')] == [
        ('annex', 'Schedule'), ('division', 'Part'),
        ('division', 'Chapter'), ('provision', 'P1')]
