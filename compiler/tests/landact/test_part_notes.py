"""Part headings above separately printed amendment citations."""
import pytest
from .test_ordinals import read


_HK_NOTE = '(11 of 2016 s. 34)'
_HK_ADDED = '(Part 2A added L.N. 113 of 2025)'
_HK = f'''Rules for operations.

Part 1
General Provisions

{_HK_NOTE}

## Section 1. Citation
These are the Rules.

## Section 2. Scope
They apply.

Part 2
Applications

{_HK_NOTE}

## Section 3. Filing
Apply here.

Part 2A
Special Applications

{_HK_ADDED}

## Section 3A. Special filing
Apply there.'''


@pytest.mark.parametrize('body', [_HK, _HK.replace('2. Scope', '2.')])
def test_detached_parts_and_editorial_notes(body):
    rows = read('s:hk-example', body)
    assert [s for k,l,s in rows if k == 'heading' and s.startswith('Part ')] == [
        'Part 1\nGeneral Provisions', 'Part 2\nApplications', 'Part 2A\nSpecial Applications']
    assert [s for k,l,s in rows if k == 'note' and s.startswith('(')] == [_HK_NOTE, _HK_NOTE, _HK_ADDED]
    assert len([k for k,l,s in rows if k == 'provision']) == 4
    assert not any(k == 'provision' and 'Part ' in s for k,l,s in rows)


@pytest.mark.parametrize('body', [_HK.replace('Part 2\n', 'Part 5\n'), _HK.replace(_HK_NOTE, '(as required)'),
                                  _HK.replace('2A added', '2B added'), _HK.replace('Part 1', 'Part 4'),
                                  _HK.replace('Applications\n', 'apply to land.\n'),
                                  _HK.replace('They apply.', 'They state “') + '”'])
def test_detached_parts_require_a_series(body):
    rows = read('s:hk-example', body)
    assert not any(k == 'note' and s == _HK_ADDED for k,l,s in rows)
