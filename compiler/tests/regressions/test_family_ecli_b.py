"""A complete ECLI remains a decision citation regardless of the citing court."""
from compiler.frontends.courts.families import jx, family


def test_explicit_ecli():
    for court in ('de-bgh','br-stj'):
        s='ECLI:EU:C:2020:1'
        rows=jx.extract('é — '+s,family(court))['citations']
        assert [(x['type'],x['raw']) for x in rows]==[('case',s)]
