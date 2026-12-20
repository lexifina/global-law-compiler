"""Path-blind provision count for English session-law folders (acceptance tool, not a parser).
It reads only the bytes of each text file in an act folder: never a file name, path or index label (index.txt,
title.md and *.json are skipped as metadata by the fixed metadata names only, never by stem).
Each file is classed from its own text:
  card     only heading lines and no prose (a title card, a bare caption): 0 provisions;
  history  opens with a legislative-history heading: 0;
  front    opens with an enactment caption (An Act, Joint/Concurrent Resolution, a publisher header,
           or a bracketed bill number such as [H. R. 1] in its first four paragraphs); after the
           caption and title paragraphs, with the enacting clause removed, no paragraph of 25 words or more that is
           not a lead-in ending in a colon and no paragraph opening with That/Provided/SEC., and no numbered
           section: 0;
  whole    an enactment caption followed by operative text: max(1, numbered sections);
  body     any other file with prose: max(1, numbered sections).
Numbered sections are lines opening with SEC./SECTION n (distinct numbers, first occurrence order); a file with
more than one is a coarse file and is reconciled against the provision count of its tree."""
import re

META = {"index.txt", "title.md", "meta.json", "toc.json", "README.md"}
CAPTION = re.compile(r"^\s*#*\s*(?:\*\*)?\s*(?:an act|a joint resolution|joint resolution|concurrent resolution|"
                     r"a resolution|resolution|an ordinance|private law \d|public law \d)\b", re.I)
PUBHDR = re.compile(r"^\s*\[\s*\d+(?:st|nd|rd|th)\s+congress\b", re.I)
HISTORY = re.compile(r"^\s*#*\s*legislative history\b", re.I)
SECN = re.compile(r"^\s*#*\s*(?:\*\*)?\s*(?:SEC\.|SECTION|Sec\.)\s*(\d+)[A-Za-z]?\.", re.M)
ENACT = re.compile(r"(?:be it enacted|resolved)\b[^.]*?\bassembled\s*[,.]?", re.I | re.S)
OPEN = re.compile(r"^(?:That|Provided|SEC\.|SECTION|Sec\.)\s*\S", re.S)
BILL = re.compile(r"^\[(?:H|S)\.\s?(?:R|J|Con)\.?", re.I)
LEADIN = re.compile(r"(?:namely|as follows|following)\s*:\s*$", re.I)


def paragraphs(text):
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def prose(p):
    return not p.lstrip().startswith("#") and len(p.split()) >= 8


def sections(text):
    seen = []
    for m in SECN.finditer(text):
        n = int(m.group(1))
        if n not in seen:
            seen.append(n)
    return seen


def classify(text):
    """-> (class, provisions, sections) for one file's text."""
    ps = paragraphs(text)
    if not ps:
        return "card", 0, []
    if HISTORY.match(ps[0]):
        return "history", 0, []
    secs = sections(text)
    if CAPTION.match(ps[0]) or PUBHDR.match(ps[0]) or any(BILL.match(p) for p in ps[:4]):
        # caption, then the title paragraph; the enacting clause is not operative text
        rest = [ENACT.sub("", p).strip() for p in ps[2:]]
        rest = [p for p in rest if p]
        oper = [p for p in rest if not p.startswith("#") and not LEADIN.search(p)
                and (len(p.split()) >= 25 or OPEN.match(p))]
        if not oper and not secs:
            return "front", 0, []
        return "whole", max(1, len(secs)), secs
    if not any(prose(p) for p in ps):
        return "card", 0, []
    return "body", max(1, len(secs)), secs


def act_count(files):
    """files: {name: bytes}. -> (provisions, per-file rows [(class, provisions, sections, name)]) in name order. The name is
    returned for the reconciliation report only; classify() never sees it."""
    rows = []
    for n in sorted(files):
        if n in META or n.endswith(".json") or n.endswith(".txt"):
            continue
        rows.append(classify(files[n].decode("utf-8", "replace")) + (n,))
    return sum(r[1] for r in rows), rows
