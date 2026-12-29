"""The reader the pilots use. Read-only: it takes no lock and writes nothing.

    rel = Store(root, read_only=True).release("current")
    for unit in rel.units():
        nodes = rel.read(unit, "nodes")

A Release is pinned to one sealed manifest: what it hands out never changes, whatever
is promoted meanwhile. The one exception is a withdrawal: revocations are re-read on
every call, and a unit built on a withdrawn source is refused from then on. So is a unit
whose source list has been collected, once any withdrawal is in force: it cannot be checked."""
from .errors import StoreError, Withdrawn


class Release:
    """One release, pinned. Made by Store.release(); never constructed directly."""

    def __init__(self, store, record, manifest, role):
        self._store = store
        self.id = record["release"]
        self.manifest_sha256 = record["manifest_sha256"]
        self.manifest = manifest
        self.role = role                       # "current", "previous", "staging" or "retired"
        self._stamp = None
        self._gone = {}
        self._unchecked = frozenset()          # units whose source list was not there to check

    def __repr__(self):
        return f"<Release {self.id} ({self.role})>"

    def identity(self):
        """The identity record of the release (contract, resolver, registry snapshot and,
        in a five-store record, the snapshots of aliases, occurrences, lineage, tombstones)."""
        return dict(self.manifest["identity"])

    def withdrawn(self):
        """{unit: [tombstones]} of the units refused because a source was withdrawn."""
        stamp = self._store._revocation_stamp()
        if stamp != self._stamp:
            revoked = self._store.revocations()
            missing = set()
            self._gone = self._store._withdrawn_units(self.manifest, revoked=revoked, tolerant=True,
                                                      unchecked=missing)
            self._unchecked = frozenset(missing)
            # An answer that could not be checked is never remembered: the list, and the
            # text with it, may be written again.
            self._stamp = None if missing else stamp
        return {unit: list(ts) for unit, ts in sorted(self._gone.items())}

    def units(self):
        """Names of the readable units, sorted (withdrawn and uncheckable units are left out)."""
        gone = self.withdrawn()
        return sorted(u for u in self.manifest["units"]
                      if u not in gone and u not in self._unchecked)

    def unit(self, name):
        """The manifest record of one unit: tree, source_list, counts, licence, build."""
        rec = self.manifest["units"].get(name)
        if rec is None:
            raise StoreError(f"release {self.id} has no unit {name!r}")
        gone = self.withdrawn().get(name)
        if gone:
            t = gone[0]
            raise Withdrawn(
                f"release {self.id} unit {name}: withdrawn ({t['reason']}, "
                f"{t.get('on') or 'date not published'}); it is no longer served",
                unit=name, tombstones=gone)
        if name in self._unchecked:
            raise StoreError(f"release {self.id} unit {name}: its source list is no longer in the "
                             "store, so it cannot be checked against the withdrawals in force")
        return dict(rec)

    def tree_key(self, unit):
        """The content key of the unit's tree (the pair release, tree is what to cite)."""
        return self.unit(unit)["tree"]

    def tree(self, unit):
        """{"tables": {name: {"sha256", "bytes"}}} of one unit."""
        return self._store.read_tree(self.tree_key(unit))

    def tables(self, unit):
        """Table names of one unit, sorted."""
        return sorted(self.tree(unit)["tables"])

    def _table(self, unit, table):
        tables = self.tree(unit)["tables"]
        if table not in tables:
            raise StoreError(f"release {self.id} unit {unit} has no table {table!r}")
        return tables[table]["sha256"]

    def read(self, unit, table, check=False):
        """The bytes of one table. check=True re-hashes them against their key."""
        return self._store.read_blob(self._table(unit, table), check=check)

    def open(self, unit, table):
        """A binary file object on one table, opened read-only (close it or use `with`)."""
        return self._store.open_blob(self._table(unit, table))


class ReaderMixin:
    """Store.release(): the way in for readers."""

    def release(self, which="current"):
        """A pinned, read-only view of one release.

        `which` is "current", "previous", or a release id. A release id must be one the
        pointer knows: the current, previous or staging release (reading the staging
        release by its id is the way to try a build without promoting it) or a retired
        one whose objects are still in the store. Refused (StoreError) when there is no
        such release, when the manifest differs from its sealed digest, or when an
        object of a unit that is not withdrawn is missing."""
        pointer = self.pointer()
        if which in ("current", "previous"):
            record, role = pointer[which], which
            if not record:
                raise StoreError(f"the store has no {which} release")
        else:
            named = [(pointer["current"], "current"), (pointer["previous"], "previous"),
                     (pointer["staging"], "staging")]
            named += [(r, "retired") for r in reversed(pointer["retired"])]
            for record, role in named:
                if record and record["release"] == which:
                    break
            else:
                raise StoreError(f"no such release: {which!r}")
        manifest = self._sealed_manifest(record)
        gone = self._withdrawn_units(manifest, tolerant=(role == "retired"))
        self._needed_objects(manifest, skip_units=gone)
        return Release(self, record, manifest, role)
