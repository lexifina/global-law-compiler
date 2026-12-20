"""Example rule (glc-macro/1, internal-consistency): two consecutive units of one act carry the same printed label.
Reads one act per JSON line on standard input; writes findings as JSON lines on standard output. Standard library only."""
import json
import sys

for line in sys.stdin:
    item = json.loads(line)
    prev = ""
    for unit in item["units"]:
        label = (unit.get("label") or "").strip()
        if label and label == prev:
            print(json.dumps({"id": item["id"], "key": unit["key"], "start": 0, "end": 0,
                              "rule": "same-label", "reason": f"label {label} follows itself"}, ensure_ascii=False))
        prev = label
