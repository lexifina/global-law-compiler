"""Example detector (glc-detector/1): the same word twice in a row, as in "the the".
Reads units as JSON lines on standard input and writes flags as JSON lines on standard output. Standard library only."""
import json
import re
import sys

PAIR = re.compile(r"\b(\w{2,})\s+(\1)\b", re.IGNORECASE)
SKIP = {"that", "had", "vous", "nous"}  # words that may repeat in correct text

for line in sys.stdin:
    unit = json.loads(line)
    text = unit["text"]
    for m in PAIR.finditer(text):
        word = m.group(1)
        if word.isdigit() or word.lower() in SKIP:
            continue
        print(json.dumps({"key": unit["key"], "start": m.start(), "end": m.end(), "quote": m.group(0),
                          "kind": "Repeated word", "reason": f"'{word}' twice in a row"}, ensure_ascii=False))
