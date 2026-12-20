"""PDF bytes -> registered text (method text_layer) with page_map, per-page method/quality, textless pages.

Recipe (recorded in the text row and in the rendition binding, so a changed recipe makes a new rendition):
  pdftotext -enc UTF-8 -eol unix <file> -   (poppler; reading order, no -layout)
  split the output on form feeds (one per page, pdftotext ends every page with one);
  per page: NFC, CR/CRLF -> LF, other C0 controls except TAB/LF -> space, trailing blanks of lines dropped;
  a page whose text is blank after that is textless: it contributes no bytes and is listed;
  every non-blank page contributes its text with a single final LF; pages are joined in page order.
Offsets are zero-based half-open UTF-8 byte offsets on the joined text; page_map holds [page, start, end]
for each page with text (contiguous from 0 to the text length; textless pages appear only in `textless`).
Rebuild check (P8): extract() twice on the same bytes, and on the bytes read back from the store, gives the
same text hash."""
import hashlib, os, re, subprocess, tempfile, unicodedata

RECIPE = "text-layer@1"
CONFIG = ["pdftotext", "-enc", "UTF-8", "-eol", "unix"]
_CTRL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")
_TRAIL = re.compile(r"[ \t]+\n")


class ExtractError(Exception):
    pass


def tool_version():
    try:
        p = subprocess.run(["pdftotext", "-v"], capture_output=True, text=True, timeout=30)
        m = re.search(r"pdftotext version ([\w.]+)", p.stderr + p.stdout)
        return m.group(1) if m else "unknown"
    except Exception:
        return "unknown"


POPPLER = tool_version()
EXTRACTOR = "%s;poppler-%s" % (RECIPE, POPPLER)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def norm_page(s):
    s = s.replace("\r\n", "\n").replace("\r", "\n")
    s = _CTRL.sub(" ", s)
    s = unicodedata.normalize("NFC", s)
    s = _TRAIL.sub("\n", s + "\n")
    s = s.strip("\n")
    return s + "\n" if s.strip() else ""


def _run(path, timeout):
    p = subprocess.run(CONFIG + [path, "-"], capture_output=True, timeout=timeout)
    if p.returncode != 0:
        raise ExtractError("pdftotext exit %d: %s" % (p.returncode, p.stderr.decode("utf-8", "replace")[:200]))
    return p.stdout.decode("utf-8", "replace")


def page_quality(s):
    """Coarse per-page reading quality of a text layer: share of letters among non-blank characters,
    and the share of replacement characters (broken font encodings show as U+FFFD or symbol runs)."""
    nb = [c for c in s if not c.isspace()]
    if not nb:
        return "textless"
    letters = sum(1 for c in nb if c.isalpha())
    bad = sum(1 for c in nb if c == "\ufffd" or unicodedata.category(c) in ("Co", "Cs", "Cn"))
    if bad / len(nb) > 0.05 or letters / len(nb) < 0.35:
        return "suspect"
    return "text"


def extract(data, timeout=600):
    """Returns dict(text=bytes, page_map=[[p,s,e]], pages=int, textless=[p], page_info=[[p, method, quality, bytes]])."""
    if not data.startswith(b"%PDF") and b"%PDF" not in data[:1024]:
        raise ExtractError("not a PDF")
    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
        f.write(data)
        path = f.name
    try:
        raw = _run(path, timeout)
    finally:
        os.unlink(path)
    parts = raw.split("\f")
    if parts and parts[-1].strip() == "":
        parts = parts[:-1]          # pdftotext ends each page with a form feed
    out, pm, textless, info, pos = [], [], [], [], 0
    for i, s in enumerate(parts, 1):
        t = norm_page(s).encode("utf-8")
        if not t:
            textless.append(i)
            info.append([i, "none", "textless", 0])
            continue
        out.append(t)
        pm.append([i, pos, pos + len(t)])
        info.append([i, "text_layer", page_quality(t.decode("utf-8")), len(t)])
        pos += len(t)
    return dict(text=b"".join(out), page_map=pm, pages=len(parts), textless=textless, page_info=info)


def page_of(page_map, s, e):
    """Pages a byte range [s, e) touches (first, last), from the page_map."""
    first = last = None
    for p, a, z in page_map:
        if a < e and s < z or (s == e and a <= s < z):
            first = p if first is None else first
            last = p
    return first, last
