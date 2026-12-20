"""FLAG-70172: identical text layers from two acquisitions keep their own origin on disk."""
import json
import os

import pytest
from glcv.bundle import Bundle
from compiler.frontends.un_pdf import b1
from test_b1_persist import sample

pytestmark = pytest.mark.skipif(not os.getenv('GLC_IDS'), reason='requires pinned identity core')


def test_rendition_names_its_own_acquisition():
    ids = b1._ids(os.environ['GLC_IDS'])
    bundle, attempts = sample()
    b1.persist(bundle, attempts, ids, b1.build_spec())
    bundle = Bundle(json.loads(json.dumps(bundle.manifest)), json.loads(json.dumps(bundle.tables)), bundle.blobs)
    acq = {a['acquisition_id']: a for a in bundle.rows('acquisition')}
    texts = bundle.rows('text')
    rends = {r['rendition_id']: r for r in bundle.rows('rendition')}
    assert len(acq) == 2 and len({t['text_sha256'] for t in texts}) == 1 and len(texts) == 2
    origins = []
    for t in bundle.rows('tree'):
        r = rends[t['rendition']]
        aid = r['ext']['acquisition']
        assert aid in acq
        # the text row joined is the one of this acquisition, never another row with the same hash
        own = [x for x in texts if x['text_sha256'] == r['text'] and x['acquisition'] == aid]
        assert len(own) == 1 and own[0]['source_sha256'] == acq[aid]['source_sha256']
        origins.append((aid, acq[aid]['path'], acq[aid].get('retrieved_at')))
    assert len({o[0] for o in origins}) == 2
    assert sorted(o[2] is None for o in origins) == [False, True]
