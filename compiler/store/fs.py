"""File access confined to the store root.

Every path is walked from the root one component at a time without following links,
and files are created, linked, renamed and removed relative to the folder reached that
way. A symbolic link anywhere below the root (folder or file) is refused, never followed.
"""
import contextlib
import errno
import hashlib
import os
import secrets
import stat

from .errors import StoreError

_DIR = os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC
_NOFOLLOW = os.O_NOFOLLOW | os.O_CLOEXEC
_LINK_ERRORS = (errno.ELOOP, errno.ENOTDIR, errno.EMLINK)


def _name(part):
    if (not isinstance(part, str) or not part or part in (".", "..")
            or "/" in part or "\x00" in part):
        raise StoreError(f"not a plain file name: {part!r:.60}")
    return part


def _refuse(parts):
    return StoreError("store path is a link or not a plain folder or file: " + "/".join(parts))


def _step(fd, part, create):
    try:
        return os.open(part, _DIR | os.O_NOFOLLOW, dir_fd=fd)
    except FileNotFoundError:
        if not create:
            raise
    with contextlib.suppress(FileExistsError):
        os.mkdir(part, 0o755, dir_fd=fd)
    return os.open(part, _DIR | os.O_NOFOLLOW, dir_fd=fd)


@contextlib.contextmanager
def folder(root, parts=(), create=False):
    """Yield a descriptor of <root>/<parts...>. FileNotFoundError when a folder is
    absent (and create is false); StoreError when any component is a link."""
    fd = os.open(root, _DIR)
    try:
        for part in parts:
            try:
                nxt = _step(fd, _name(part), create)
            except OSError as e:
                if e.errno in _LINK_ERRORS:
                    raise _refuse(parts) from None
                raise
            os.close(fd)
            fd = nxt
        yield fd
    finally:
        os.close(fd)


def open_file(root, parts):
    """Open a regular file for reading (binary). FileNotFoundError when absent."""
    with folder(root, parts[:-1]) as fd:
        try:
            ffd = os.open(_name(parts[-1]), os.O_RDONLY | os.O_NONBLOCK | _NOFOLLOW, dir_fd=fd)
        except OSError as e:
            if e.errno in _LINK_ERRORS:
                raise _refuse(parts) from None
            raise
    if not stat.S_ISREG(os.fstat(ffd).st_mode):
        os.close(ffd)
        raise _refuse(parts)
    return os.fdopen(ffd, "rb")


def read_bytes(root, parts):
    """All bytes of the plain file at root/parts, reached without following a link."""
    with open_file(root, parts) as f:
        return f.read()


def stat_file(root, parts):
    """The stat record of a regular file, or None when absent. Links are refused."""
    try:
        with folder(root, parts[:-1]) as fd:
            st = os.stat(_name(parts[-1]), dir_fd=fd, follow_symlinks=False)
    except FileNotFoundError:
        return None
    if not stat.S_ISREG(st.st_mode):
        raise _refuse(parts)
    return st


def names(root, parts=()):
    """Sorted entry names of the folder at root/parts (one listing, no descent)."""
    with folder(root, parts) as fd:
        return sorted(os.listdir(fd))


def _temp(tfd, prefix):
    name = prefix + secrets.token_hex(12)
    fd = os.open(name, os.O_WRONLY | os.O_CREAT | os.O_EXCL | _NOFOLLOW, 0o600, dir_fd=tfd)
    return name, fd


def write_file(root, parts, data, mode=0o644, replace=True):
    """Write a small file through <root>/tmp, then put it in place with one rename
    (replace=True) or one link that never replaces anything (replace=False; returns
    False when the name is already taken)."""
    with folder(root, ("tmp",)) as tfd:
        tmp, fd = _temp(tfd, "file-")
        try:
            with os.fdopen(fd, "wb") as f:
                f.write(data)
                f.flush()
                os.fchmod(f.fileno(), mode)
                os.fsync(f.fileno())
            name = _name(parts[-1])
            with folder(root, parts[:-1]) as dfd:
                if replace:
                    with contextlib.suppress(FileNotFoundError):
                        st = os.stat(name, dir_fd=dfd, follow_symlinks=False)
                        if not stat.S_ISREG(st.st_mode):
                            raise _refuse(parts)
                    os.replace(tmp, name, src_dir_fd=tfd, dst_dir_fd=dfd)
                    placed = True
                else:
                    try:
                        os.link(tmp, name, src_dir_fd=tfd, dst_dir_fd=dfd, follow_symlinks=False)
                        placed = True
                    except FileExistsError:
                        placed = False
                os.fsync(dfd)
        finally:
            with contextlib.suppress(FileNotFoundError):
                os.unlink(tmp, dir_fd=tfd)
    return placed


def put_object(root, chunks, base="objects"):
    """Stream chunks into <root>/<base>/<first two hex>/<sha256>. An object already
    present is never replaced. Returns (key, size, newly stored)."""
    h, size = hashlib.sha256(), 0
    with folder(root, ("tmp",)) as tfd:
        tmp, fd = _temp(tfd, "obj-")
        try:
            with os.fdopen(fd, "wb") as f:
                for chunk in chunks:
                    h.update(chunk)
                    f.write(chunk)
                    size += len(chunk)
                f.flush()
                os.fchmod(f.fileno(), 0o444)
                os.fsync(f.fileno())
            key = h.hexdigest()
            with folder(root, (base, key[:2]), create=True) as dfd:
                try:
                    os.link(tmp, key, src_dir_fd=tfd, dst_dir_fd=dfd, follow_symlinks=False)
                    placed = True
                except FileExistsError:
                    placed = False
                    st = os.stat(key, dir_fd=dfd, follow_symlinks=False)
                    if not stat.S_ISREG(st.st_mode) or st.st_size != size:
                        raise StoreError(f"object in the store does not match its key: {key}")
                os.fsync(dfd)
        finally:
            with contextlib.suppress(FileNotFoundError):
                os.unlink(tmp, dir_fd=tfd)
    return key, size, placed


def hash_file(root, parts):
    """SHA-256 (hex) of the plain file at root/parts, read in pieces of 1 MiB."""
    h = hashlib.sha256()
    with open_file(root, parts) as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def remove(root, parts):
    """Remove one name (a link is removed, never followed). True when something went."""
    try:
        with folder(root, parts[:-1]) as fd:
            os.unlink(_name(parts[-1]), dir_fd=fd)
    except FileNotFoundError:
        return False
    return True


def make_folder(root, parts):
    """Create one new folder; FileExistsError when the name is taken."""
    with folder(root, parts[:-1]) as fd:
        os.mkdir(_name(parts[-1]), 0o755, dir_fd=fd)


def remove_folder(root, parts):
    """Remove a folder of plain files (one level), not following links."""
    with folder(root, parts[:-1]) as fd:
        name = _name(parts[-1])
        try:
            sub = os.open(name, _DIR | os.O_NOFOLLOW, dir_fd=fd)
        except FileNotFoundError:
            return
        except OSError as e:
            if e.errno in _LINK_ERRORS:
                raise _refuse(parts) from None
            raise
        try:
            for entry in os.listdir(sub):
                os.unlink(entry, dir_fd=sub)
        finally:
            os.close(sub)
        os.rmdir(name, dir_fd=fd)


def append_line(root, parts, line):
    """Append one line to the file at root/parts (created when absent, never a link)."""
    with folder(root, parts[:-1]) as fd:
        ffd = os.open(_name(parts[-1]), os.O_WRONLY | os.O_APPEND | os.O_CREAT | _NOFOLLOW,
                      0o644, dir_fd=fd)
        try:
            os.write(ffd, line)
            os.fsync(ffd)
        finally:
            os.close(ffd)


def scan(root, parts):
    """(name, stat record) of every entry of one folder, links not followed."""
    with folder(root, parts) as fd:
        return [(n, os.stat(n, dir_fd=fd, follow_symlinks=False)) for n in sorted(os.listdir(fd))]


def touch(root, parts, size=None):
    """Refresh the time of a stored file. False when absent; StoreError when the name is
    not a regular file or (size given) holds another number of bytes."""
    try:
        with folder(root, parts[:-1]) as fd:
            name = _name(parts[-1])
            st = os.stat(name, dir_fd=fd, follow_symlinks=False)
            if not stat.S_ISREG(st.st_mode) or (size is not None and st.st_size != size):
                raise StoreError("stored file is not what its name says: " + "/".join(parts))
            os.utime(name, dir_fd=fd, follow_symlinks=False)
    except FileNotFoundError:
        return False
    return True
