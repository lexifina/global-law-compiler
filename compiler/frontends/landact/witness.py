"""Chaptered witnesses where every level, down to list letters, is a line."""
import re

from ..common.boundaries import _quotes
from ..common.label_numbers import to_roman


_NUM = re.compile('[1-9][0-9]{0,3}')
_LEADER = re.compile(r'\.(?: \.){15,}')


def _title(text):
    return 2 < len(text) <= 100 and text[0].isupper() and text[-1] not in ',;:—' and not text.startswith(('Part ', 'PART '))


def _row(a, b, step):
    return dict(a=a, b=b, path=[step], context=[], label_raw=None)


def _sections(lines, a, b, part, last):
    # In an operative section the number FOLLOWS the caption and
    # subsection numbering resets to one. In a deleted section the number
    # follows a leader of dots. A deleted subsection has the opposite
    # order: its leader can precede the NEXT subsection number, so commit
    # markers backwards only from an established boundary.
    cuts = []
    for i in range(b-2, a, -1):
        if not _NUM.fullmatch(lines[i+1]):
            continue
        stop = cuts[-1]['a'] if cuts else b
        deleted = bool(_LEADER.fullmatch(lines[i]))
        if deleted:
            if stop != i+2:
                continue
        elif not (_title(lines[i]) and i+2 < stop and (
                lines[i+2] == '1' or (i >= a+3 and _LEADER.fullmatch(lines[i-2])
                                       and _NUM.fullmatch(lines[i-1]) and lines[i+2][:1].isupper()))):
            continue
        lab = lines[i+1]
        c = _row(i, stop, 'sec:'+lab)
        c.update(context=[part], label_raw=lab, deletion_group=deleted)
        if not deleted:
            c.update(caption=i)
        cuts.append(c)
    cuts.reverse()
    marker = False
    if not cuts or cuts[0]['a'] > a+2 or (cuts[0]['a'] == a+2 and not _title(lines[a+1])):
        return
    cuts[0]['display_head'] = True
    for c in cuts:
        n = int(c['label_raw'])
        if n <= last or (not last and n != 1) or (n != last+1 and not (c['deletion_group'] or marker)):
            return
        last, marker = n, c['deletion_group']
    return cuts


def _paragraphs(lines, a, b):
    nums = []
    sub = 0
    for k in range(a, b):
        if not _NUM.fullmatch(lines[k]):
            continue
        n = int(lines[k])
        if k+1 == b:
            return
        if n == len(nums)+1:
            nums.append(k)
            sub = 0
        elif not nums or n != sub+1 or (not sub and nums[-1]+1 != k):
            return
        else:
            sub = n
    if len(nums) < 2:
        return
    rows = []
    for k, stop in zip(nums, nums[1:]+[b]):
        c = _row(k, stop, 'para:'+lines[k])
        c.update(label_raw=lines[k])
        rows.append(c)
    return rows


def _schedule(lines, a, b, step):
    if b-a < 4 or not _title(lines[a+1]) or not re.fullmatch(r'Sections? \d.+\.', lines[a+2]):
        return
    body = a+3
    parts = [i for i in range(body, b) if lines[i].startswith('PART ')]
    if parts:
        if parts[0] != body:
            return
        chunks = []
        for n, (k, stop) in enumerate(zip(parts, parts[1:]+[b]), 1):
            roman = to_roman(n)
            disp = 'PART '+roman
            if lines[k] == disp and k+2 < stop and _title(lines[k+1]):
                c = _row(k+2, stop, 'text')
            elif k+1 == stop and lines[k].startswith(disp) and _LEADER.fullmatch(lines[k][len(disp):]):
                c = _row(k, stop, 'text')
                c.update(inline_start=len(disp), deletion_group=True)
            else:
                return
            level = 'part:'+roman.lower()
            c.update(context=[step, level], path=[level, 'text'], display_head=True, parent_attachment=step)
            chunks.append(c)
        chunks[0].update(attachment=lines[a], inner_head=body)
        return chunks
    if lines[body] == '1':
        rows = _paragraphs(lines, body, b)
        if not rows:
            return
    elif any(_NUM.fullmatch(t) for t in lines[body:b]):
        return
    else:
        rows = [_row(body, b, 'text')]
    for c in rows:
        c.update(context=[step], parent_attachment=step)
    rows[0].update(display_head=True, attachment=lines[a])
    return rows


def chaptered(lines, start):
    if len(lines)-start < 10 or lines[start+2] != 'Part I':
        return
    year = re.fullmatch(r'.+ Act (\d{4})(?: \(repealed [0-9.]+\))?', lines[start])
    if not year or not re.fullmatch(year[1]+r' c\. [1-9]\d*', lines[start+1]):
        return
    end = len(lines)
    while not lines[end-1].strip():
        end -= 1
    if lines.count('SCHEDULES') != 1 or any(not t.strip() or t.startswith('#') for t in lines[start:end]):
        return
    boundary = lines.index('SCHEDULES')
    parts = [i for i in range(start+2, boundary) if lines[i].startswith(('Part ', 'PART '))]
    covers = [i for i in range(start+2, end) if lines[i].startswith('SCHEDULE ')]
    if len(parts) < 2 or not covers or covers[0] != boundary+1:
        return
    chunks = [_row(start, start+2, 'title')]
    last = 0
    for n, (a, b) in enumerate(zip(parts, parts[1:]+[boundary]), 1):
        roman = to_roman(n)
        if lines[a] != 'Part '+roman:
            return
        run = _sections(lines, a, b, 'part:'+roman.lower(), last)
        if not run:
            return
        chunks.extend(run)
        last = int(run[-1]['label_raw'])
    chunks.append(_row(boundary, boundary+1, 'title'))
    for n, (a, b) in enumerate(zip(covers, covers[1:]+[end]), 1):
        if lines[a] != 'SCHEDULE '+str(n):
            return
        run = _schedule(lines, a, b, 'sch:'+str(n))
        if not run:
            return
        chunks.extend(run)
    # An enacted quotation can itself contain a complete numbered run.
    cuts = {c['a'] for c in chunks} | set(covers) | set(parts)
    stack = []
    for i in range(start, end):
        if stack and (i in cuts or lines[i].startswith('PART ')):
            return
        _quotes(stack, lines[i])
    if not stack:
        return chunks
