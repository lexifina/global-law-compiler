"""The regulations precede the scheduled references, not vice versa."""
import pytest
from .test_adapter import rec, all_pass
from .test_corekeys import build, ids
from compiler.frontends.landact import adapter


IE = '''---
jurisdiction: IE
title: Sample Regulations
---

In exercise of the powers conferred by the Act, the following regulations are made:

## 1.

1. These Regulations take effect today.

Definitions

## 2.

2. In these regulations a day means a calendar day.

## 3.

3. The articles set out in the schedules apply.

Schedule 1

List of instruments

Schedule 2

Part 1

Contravention of Provision of Council Regulation

Article 2

Article 3

Article 3a

Article 3b (1)

Article 4

GIVEN under the Official Seal of the Minister,

30 August 2018.

1 OJ No. L 121, 3.5.2013, p. 1'''


@pytest.mark.parametrize('doc,labs', [(IE, ['Schedule 1', 'Schedule 2']),
                                      (IE.replace('Schedule 1\n\nList of instruments\n\n', ''), ['Schedule 2']),
                                      (IE.replace('List of instruments\n\n', ''), ['Schedule 1', 'Schedule 2'])])
def test_body_before_scheduled_references(doc, labs):
    b, _ = build([(rec('m', unit='2:ie-statutory-instruments'), doc.encode())])
    all_pass(b)
    text = adapter.as_text(doc.encode())
    words = {o['address']: o['pexpr'] for o in b.rows('occurrence')}
    assert list(words) == ['reg:1', 'reg:2', 'reg:3']
    assert words["reg:2"] == ids.pexpr_key("Definitions In these regulations a day means a calendar day.")
    assert words['reg:3'] == ids.pexpr_key('The articles set out in the schedules apply.')
    anns = [x for x in b.rows('node') if x['kind'] == 'annex']
    assert [x.get('label_raw') for x in anns] == labs
    last = text[slice(*anns[-1]['segments'][0][1:3])]
    assert last.startswith(b'Schedule 2') and last.endswith(b'Article 4')
    assert any(text[slice(*n['segments'][0][1:3])].startswith(b'GIVEN under')
               for n in b.rows('node') if n['kind'] == 'furniture')


@pytest.mark.parametrize('old,new', [('## 3.', '## 4.'), ('3. The', '6. The'), ('IE', 'GB'),
                                    ('Schedule 2', 'Schedule 4'), ('Schedule 1', '“\nSchedule 1'),
                                    ('In exercise of', 'Using'), ('GIVEN under', 'Draft under')])
def test_require_matching_body_and_terminal_seal(old, new):
    lines = IE.replace(old, new).splitlines()
    assert not adapter.scheduled_regulations(lines, 5, adapter.read_frontmatter(lines)[0])
