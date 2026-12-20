"""Independent three-way join for fully text-readable multi-member samples."""
from collections import Counter
from hashlib import sha256
from pathlib import PurePosixPath
from unicodedata import normalize


def match_members(uid, root, inventory, rows, sources, shard):
    """Match ordered absolute paths and bytes against positions and unordered sources.

    Supply the independent unit root and the tree's actual store shard. These are
    bindings, not a span or key check. Metadata and alternative renditions must
    be accounted separately. Reject incomplete evidence, including unread rows.
    """
    def require(ok, what, position=None):
        if not ok:
            raise ValueError((uid, what, position))

    require(uid and shard and len(inventory) == len(rows) == len(sources) > 0, 'frame')
    require(root.startswith('/') and '..' not in root.split('/'), 'root')
    route = 'held' if shard.endswith('/held') else 'emit'
    tree = rows[0].get('tree_id')
    require(isinstance(tree, str) and tree, 'tree')
    by_path = {r.get('path'): r for r in sources}
    require(len(by_path) == len(sources), 'repeated source')
    seen = set()
    count = Counter()
    result = []
    for i, ((name, data), row) in enumerate(zip(inventory, rows), 1):
        path = PurePosixPath(name)
        rel = path.relative_to(root)
        require(str(path) == name and '..' not in rel.parts and rel.name, 'path', i)
        source = by_path.pop(name, None)
        require(source and source.get('shard') == shard, 'shard/source', i)
        aid = row.get('acquisition')
        require(isinstance(aid, str) and aid and aid not in seen, 'acquisition', i)
        seen.add(aid)
        raw = sha256(data).hexdigest()
        text = normalize('NFC', data.decode().replace('\r\n', '\n').replace('\r', '\n'))
        digest = sha256(text.encode()).hexdigest()
        for item in (source, row):
            require(item.get('id') == uid and item.get('tree_id') == tree and
                    item.get('acquisition') == aid and item.get('source_sha256') == raw,
                    'binding', i)
        require(row.get('file') == path.name and row.get('path') == str(rel), 'location', i)
        require(row.get('read') is True and row.get('text_sha256') == digest and
                row.get('route') == route, 'rendition', i)
        for key, expected in [('bytes', len(data)), ('position', i), ('duplicate_index', count[digest])]:
            require(type(row.get(key)) is int and row[key] == expected, key, i)
        result.append((aid, i, raw, digest, count[digest]))
        count[digest] += 1
    return result
