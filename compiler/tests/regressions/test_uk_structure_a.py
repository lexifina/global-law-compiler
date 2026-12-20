"""FLAG-10191: equal rendered text need not describe the same tree."""
import pytest


def test_structural_input_is_bound():
    run = pytest.importorskip('compiler.frontends.clml.run')
    xml = (b'<Legislation NumberOfProvisions="1"><Secondary><Body><P1><Pnumber>1'
           b'</Pnumber><P1para>%s</P1para></P1></Body></Secondary></Legislation>')

    def emit(body):
        out = {}
        rec = dict(id='uksi/2000/1', version='made', holding='held', path='1.xml',
                   original_url='https://www.legislation.gov.uk/uksi/2000/1', commit='a'*40)
        run.adapter.emit(out, rec, xml % body, {rec['id']}, run.keys, 'test')
        return (out['tree'][0]['tree_id'], tuple(r['kind'] for r in out['node']),
                len(out.get('reference', [])))

    bodies = (b'<Text>Alpha</Text>', b'<BlockAmendment><Text>Alpha</Text></BlockAmendment>',
              b'<P2><P2para><Text>Alpha</Text></P2para></P2>',
              b'<Text><Citation URI="http://www.legislation.gov.uk/id/uksi/2000/1">Alpha</Citation></Text>')
    results = list(map(emit, bodies))
    assert results == list(map(emit, bodies))
    assert len({r[1:] for r in results}) == len(results)
    assert len({r[0] for r in results}) == len(results), results
