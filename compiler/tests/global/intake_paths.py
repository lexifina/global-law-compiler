"""Read-only census path checks for a static input snapshot, before any enumeration or open."""
import stat


def _name(name):
    return (isinstance(name, str) and bool(name) and name not in ('coe-ecthr', 'SEALED.md')
            and not name.startswith('.') and '/' not in name and '\x00' not in name)


def member(parent, name):
    return _name(name) and allowed(parent / name, directory=True)


def allowed(path, *, directory=False):
    """Fail closed on link, special file, marker (including dangling link), or lookup error."""
    if not path.is_absolute() or not all(map(_name, path.parts[1:])):
        return False
    try:
        for folder in reversed((path, *path.parents) if directory else path.parents):
            if not stat.S_ISDIR(folder.lstat().st_mode):
                return False
            try:
                (folder / 'SEALED.md').lstat()
            except FileNotFoundError:
                continue
            return False
        return directory or stat.S_ISREG(path.lstat().st_mode)
    except OSError:
        return False
