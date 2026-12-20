"""Diagnostic partition of inventory deltas, not a release-policy decision."""
from collections.abc import Iterable


def inventory(profile: str | None, manifest: Iterable[str], sources: Iterable[str],
              text_table: Iterable[str] | None) -> tuple[str, set[str], set[str]]:
    """Contrast the manifest with the source set or the materialized profile closure.

    None means no text table. An empty materialized table is distinct. Input
    digests are already validated; repetition and byte integrity are separate
    checks. An empty delta is not proof that the inventory scope is declared.
    """
    stated, expected = set(manifest), set(sources)
    scope = 'source'
    if profile == 'taxast/1' and text_table is not None:
        scope = 'source+text'
        expected.update(text_table)
    return scope, expected - stated, stated - expected
