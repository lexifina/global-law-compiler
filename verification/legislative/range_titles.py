"""Independent reading aids for a Czech publication; no tree classification."""
import re


def expand(contents: bytes) -> list[tuple[int, int, int]]:
    """Return (first, last, offset) for each contents row marked Čl. at left.

    Keep source order, repetitions and gaps visible to the reader. Do not
    turn page numbers, headings or unnumbered paragraphs into articles.
    """
    contents.decode('utf-8')
    result = []
    for line in re.finditer('^Čl[.] '.encode(), contents, re.MULTILINE):
        label = re.match(rb'([1-9][0-9]*)(?:-([1-9][0-9]*))?(?=[ \t])', contents[line.end():])
        if not label:
            raise ValueError(f'Unexpected label at {line.start()}')
        lo, hi = int(label[1]), int(label[2] or label[1])
        if label[2] and hi <= lo:
            raise ValueError(f'Unexpected range at {line.start()}')
        result.append((lo, hi, line.start()))
    return result


def before(raw: bytes, offset: int) -> tuple[int, int] | None:
    """Candidate all-caps topic label immediately before a body marker.

    Compare to contents and read the boundaries, including inline titles,
    rather than assuming the topic always starts on a new line.
    """
    if offset < 0 or not raw.startswith('ČLÁNEK '.encode(), offset):
        raise ValueError('Expected an article marker')
    end = raw[:offset].rstrip()
    title = re.search(r'[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ,\s]+\Z', end.decode('utf-8'))
    if title and any(c.isalpha() for c in title[0]):
        return len(end) - len(title[0].strip().encode()), len(end)
    return None
