#!/usr/bin/env python3
"""Print the ```bash blocks of a guide page, in order, as one script.

    python3 -I tools/guide_blocks.py docs/reproduce/collect.md > collect.sh && bash collect.sh

Blocks fenced as ```bash are the tested commands of a page, to run in order in one shell from an empty folder.
Blocks fenced as ```sh are alternatives, optional steps or templates; ```text blocks are expected output.
This is how the pages were tested (verification/reproduce/<page>-2026-12-17.txt).
"""
import re
import sys

FENCE = re.compile(r'^```bash[ \t]*\n(.*?)^```[ \t]*$', re.M | re.S)


def blocks(markdown):
    return [m.group(1) for m in FENCE.finditer(markdown)]


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        raise SystemExit('usage: guide_blocks.py PAGE.md')
    with open(argv[0], encoding='utf-8') as f:
        found = blocks(f.read())
    if not found:
        raise SystemExit('no bash blocks')
    for i, b in enumerate(found, 1):
        sys.stdout.write(f'# --- block {i} of {len(found)}\n{b}')


if __name__ == '__main__':
    main()
