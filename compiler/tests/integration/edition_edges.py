"""Check scoped legacy links within one frozen inventory, not legal identity."""
from collections import Counter, defaultdict
from pathlib import PurePosixPath


class EditionIndex:
    def __init__(self):
        self._place = {}
        self._paths = defaultdict(set)
        self._stems = defaultdict(set)
        self._counts = Counter()

    def edition(self, tree, place, path):
        if not tree or tree in self._place or not place or not path:
            raise ValueError('incomplete or repeated tree')
        self._place[tree] = place
        self._paths[place, path].add(tree)
        self._stems[place, PurePosixPath(path).stem].add(tree)

    def record(self, tree, alias):
        if tree not in self._place:
            raise KeyError(tree)
        self._counts[tree, alias] += 1

    def resolve(self, source, alias, cross_file=None, target_file=None):
        """Diagnostic witness only. Neither scope can fall back to a bare ID."""
        place = self._place.get(source)
        if not place or not isinstance(alias, str) or not alias or alias.startswith('n:'):
            return None
        target = source
        if cross_file is not None or target_file is not None:
            if target_file is not None and cross_file is not None:
                return None
            index, value = ((self._paths, target_file) if target_file is not None
                            else (self._stems, cross_file))
            if not isinstance(value, str) or not value:
                return None
            matches = index.get((place, value), ())
            if len(matches) != 1:
                return None
            target, = matches
        if self._counts[target, alias] == 1:
            return target, alias
        return None
