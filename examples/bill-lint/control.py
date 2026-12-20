"""The control: print 376/0's normative text with six planted slips, one for each kind of check, to show that each
check can fail. Not a real bill.

    python3 control.py czechia-law/navrhy/snemovna/2025/376/t037600.md control-376.md
"""
import sys
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding="utf-8").read()
cut = t.find("DŮVODOVÁ ZPRÁVA")
t = t[:cut].rstrip() + "\n"
plants = [
    ("V § 253 odst. 2 písm. c) a v § 274 odst. 2 písm. c)", "V § 253 odst. 4 písm. c) a v § 274 odst. 2 písm. c)"),   # unit that does not exist
    ("Za § 103 se vkládá nový § 103a, který", "Za § 103 se vkládá nový § 102a, který"),                                # new section that exists already
    ("\\10. V § 274 odst. 2 písm. b) se za slovo „zaměstnání“", "\\10. V § 274 odst. 2 písm. b) se za slovo „zaměstnanec“"),  # words not there
    ("(3) Odnětím svobody na jeden rok až pět let", "(3) Odnětím svobody na šest let až pět let"),                     # penalty range
    ("\\4. Na konci § 135", "\\5. Na konci § 135"),                                                                      # point numbering
    ("podle § 70 odst. 2 písm. a)", "podle § 70 odst. 9 písm. a)"),                                                    # reference to a unit that does not exist
]
for a, b in plants:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
t = t.replace('dokument: "Návrh zákona včetně důvodové zprávy"', 'dokument: "CONTROL, not a real bill: print 376/0 with six planted slips"')
open(dst, "w", encoding="utf-8", newline="\n").write(t)
print("planted", len(plants))
