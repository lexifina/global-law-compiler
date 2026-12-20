"""Text layer of a PDF as its own hashed artefact.

raw: the exact stdout of `pdftotext -layout <pdf> -` (poppler); its sha256 is the regenerated stream hash and
equals the corpus metadata text_sha256 where the corpus records one.
text: per page (pages split on form feed), UTF-8 decoded, NFC, CR LF and CR as LF; pages whose text is blank
are left out of the text and listed in `blank`; the kept pages are joined in page order and page_map gives
[page, start, end] byte ranges over the joined text."""
import hashlib, os, re, subprocess, sys, unicodedata

HELPERS = os.environ.get("GLC_PDFTEXT_HELPERS", "/data/lint/work/rate/helpers")
OPTS = ["-layout"]
BLANK = re.compile(r"^[\s\x00]*$")


def poppler_version():
    r = subprocess.run(["pdftotext", "-v"], capture_output=True)
    m = re.search(rb"version ([0-9.]+)", r.stderr + r.stdout)
    return m.group(1).decode() if m else "unknown"


POPPLER = poppler_version()
EXTRACTOR = "text-layer@poppler-%s%s" % (POPPLER, "".join(OPTS))


class ExtractError(Exception):
    pass


def raw_text(path, timeout=900):
    """pdftotext stdout bytes, through the shared result cache when it is reachable."""
    if HELPERS not in sys.path:
        sys.path.insert(0, HELPERS)
    try:
        from pdftext import pdftotext_rc
    except ImportError:
        pdftotext_rc = None
    try:
        if pdftotext_rc is not None:
            rc, out, err, _ = pdftotext_rc(path, OPTS, timeout=timeout)
        else:
            r = subprocess.run(["pdftotext", *OPTS, os.fspath(path), "-"], capture_output=True, timeout=timeout)
            rc, out, err = r.returncode, r.stdout, r.stderr
    except subprocess.TimeoutExpired:
        raise ExtractError("timeout")
    if rc != 0:
        raise ExtractError("pdftotext exit %d: %s" % (rc, err[:200].decode("utf-8", "replace")))
    return out


def page_count(path):
    r = subprocess.run(["pdfinfo", os.fspath(path)], capture_output=True, timeout=120)
    m = re.search(rb"^Pages:\s+(\d+)", r.stdout, re.M)
    return int(m.group(1)) if m else None


def norm(b):
    s = b.decode("utf-8", "replace")
    s = unicodedata.normalize("NFC", s.replace("\r\n", "\n").replace("\r", "\n"))
    return s.encode("utf-8"), s.count("\ufffd")


def split(raw, pages=None):
    """raw bytes -> dict(text, page_map, blank, raw_sha256, text_sha256, pages, replaced)."""
    parts = raw.split(b"\f")
    if parts and not parts[-1].strip():   # pdftotext ends every page with a form feed
        parts = parts[:-1]
    n = pages if pages is not None else len(parts)
    buf, pm, blank, pos, rep = [], [], [], 0, 0
    for i, p in enumerate(parts, 1):
        t, r = norm(p)
        rep += r
        if BLANK.match(t.decode("utf-8")):
            blank.append(i)
            continue
        if not t.endswith(b"\n"):
            t += b"\n"
        buf.append(t)
        pm.append([i, pos, pos + len(t)])
        pos += len(t)
    blank += list(range(len(parts) + 1, (n or 0) + 1))   # pages pdfinfo counts but the stream does not carry
    text = b"".join(buf)
    return dict(text=text, page_map=pm, blank=blank, raw_sha256=hashlib.sha256(raw).hexdigest(),
                text_sha256=hashlib.sha256(text).hexdigest(), pages=n, stream_pages=len(parts), replaced=rep)


def extract(path, timeout=900):
    return split(raw_text(path, timeout), page_count(path))
