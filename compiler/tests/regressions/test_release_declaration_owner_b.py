"""Release declarations must agree with the expression's recorded work."""
import pytest


@pytest.mark.parametrize('side', ['occurrence', 'successor', 'both'])
@pytest.mark.parametrize('operation', ['build', 'check'])
def test_complete_owner(side, operation):
    rules = pytest.importorskip('compiler.tests.identity.test_release_rules')
    w = rules.World()
    a, b = w.works
    x, y, _ = w.versions
    w.see(a, x, 'art:1')
    w.edge(a, x, y)
    stores = w.stores()
    doc = rules.accepted(stores, complete=[(a, x)])
    rules.refused('lineage_endpoint_absent', stores, complete=[(a, y)])
    bad = {'occurrence': [(b, x)], 'successor': [(b, y)],
           'both': [(a, x), (b, x)]}[side]
    with pytest.raises(rules.IdentityError):
        if operation == 'build':
            rules.manifest.build('g1', stores, complete=bad)
        else:
            rules.manifest.check(doc, stores, complete=bad)
