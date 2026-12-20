"""Decision S8: a repeal identifies a real retired provision, not a future mint."""
import pytest


@pytest.mark.xfail(reason="FLAG-10190 (main predates dda601b)", raises=pytest.fail.Exception, strict=False)
def test_repeal_of_never_registered_provision():
    from compiler.ids import manifest
    from compiler.ids.canon import IdentityError
    from compiler.ids.registry import Registry
    from compiler.ids.tombstone import Tombstones, tombstone

    registry = Registry()
    empty = registry.snapshot()
    key = registry.mint('provision', 'first_seen', 1)
    row = tombstone(key, 'provision', '2026-01-01', '2026-01-02T00:00:00Z',
                    'amending_act', 'repealed', 'Act-2', True)
    registry.retire(key, row['tombstone_id'], 2)
    stores = dict.fromkeys(manifest.STORES, b'')
    stores.update(registry=registry.snapshot(), tombstones=Tombstones([row]).snapshot())
    manifest.check(manifest.build(2, stores), stores)
    stores['registry'] = empty
    with pytest.raises(IdentityError):
        manifest.build(2, stores)
