"""FLAG-60123: Dutch decisions carry statute and decision citations. FLAG-30128: an ECLI court code is 1 to 7
letters or digits in any case (ECLI:DE:BVerwG, ECLI:EU:C), recalled whole by every family."""
import os
import pytest
from compiler.frontends.courts.families import family, jx

NL = ('Uitspraak\n\n201901234/1/A2\n\nOverwegingen\n\n1. Ingevolge artikel 2, tweede lid, van de Wet milieubeheer '
      'en artikel 8:69a van de Awb, zie ook de uitspraak van 3 mei 2025, ECLI:NL:RVS:2025:1814, is het beroep '
      'ongegrond.\n\nBeslissing\n\nDe Afdeling verklaart het beroep ongegrond.')


def test_nl_text_gives_leg_and_case():
    cs = jx.extract(NL, family('nl-rvs'))['citations']
    raws = {(c['type'], c['raw']) for c in cs}
    assert ('case', 'ECLI:NL:RVS:2025:1814') in raws
    legs = [r for t, r in raws if t == 'leg']
    assert any(r.startswith('artikel 2, tweede lid') for r in legs), legs
    assert any(r.startswith('artikel 8:69a') for r in legs), legs


def test_nl_emit_writes_reference_rows(tmp_path, monkeypatch):
    from compiler.frontends.courts import adapter, ident
    monkeypatch.setattr(adapter.inventory, 'ROOT', str(tmp_path))
    out = {}
    adapter.emit(out, 'nl-rvs', dict(decision_id='ECLI_NL_RVS_2025_9', fetched_at='2026-12-14T00:00:00Z'),
                 'd.txt', NL.encode(), ident.Minter(), 'r')
    kinds = {r['ext']['type'] for r in out.get('reference', [])}
    assert kinds == {'leg', 'case'}


ECLIS = ['ECLI:DE:BVerwG:2020:120320U3C1.19.0', 'ECLI:DE:BVerfG:2019:rs20191106.1bvr001613',
         'ECLI:EU:C:2019:1046', 'ECLI:EU:T:2018:123', 'ECLI:NL:HR:2020:1', 'ECLI:FR:CECHR:2021:448951.20210415',
         'ECLI:IT:CASS:2020:1234CIV', 'ECLI:ES:TS:2020:1', 'ECLI:BE:GHCC:2021:ARR.001', 'ECLI:AT:OGH0002:2020:0010OB00001.20A.0101.000']


@pytest.mark.parametrize('court', ['de-bgh', 'fr-ce', 'in-sc', 'nl-rvs', 'ch-bger', 'pt-stj', 'cz-ns', 'br-stj'])
@pytest.mark.parametrize('ecli', ECLIS)
def test_ecli_recall(court, ecli):
    text = 'Vgl. %s. Weiter.' % ecli
    cases = [c['raw'] for c in jx.extract(text, family(court))['citations'] if c['type'] == 'case']
    assert ecli in cases, (court, cases)
    assert not [c for c in cases if c != ecli and ecli.startswith(c)], cases   # never cut short


@pytest.mark.parametrize('fam', ['fam_de', 'fam_fr', 'fam_in', 'fam_nl'])
def test_family_patterns_mixed_case(fam):
    import importlib
    m = importlib.import_module('compiler.frontends.courts.families.' + fam)
    s = 'siehe ECLI:DE:BVerwG:2020:120320U3C1.19.0 hier'
    hits = [x.group(0) for x in m.case.finditer(s) if x.group(0).startswith('ECLI')]
    assert hits and hits[0].startswith('ECLI:DE:BVerwG:2020:120320U3C1.19'), hits
