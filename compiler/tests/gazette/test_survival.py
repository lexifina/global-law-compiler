"""Detached text may stay under a surviving division but not a closed one."""
from compiler.frontends.common.survival import surviving_depth


def test_detached_parent():
    parents = {'part': 'act', 'chapter': 'part', 'section': 'chapter', 'transition': 'part'}
    stack = ['part', 'chapter', 'section']
    assert surviving_depth(stack, 'transition', parents) == 1
    assert surviving_depth(stack, 'act', parents) == 0
    assert surviving_depth(stack, None, parents) == 0
    assert surviving_depth(stack, 'section', parents) == 3
    assert surviving_depth(stack, 'chapter', parents) == 2
    assert surviving_depth(stack, 'missing', parents) == 0
    assert len(stack) == 3


def test_never_reopen_after_context_change():
    assert surviving_depth(['old', 'chapter'], 'chapter', {'chapter': 'new'}) == 0
    assert surviving_depth([], 'act', {}) == 0
