"""Margin headings set apart from their section number in PDF texts (pdffam._margin_captions), from real acts.

PK: the Bank of Khyber Act (pdffam sample tree t:1e54f704), each margin note printed before its section's number
line ('Overriding clause.' then '2.'). WLS: a Welsh temporary traffic order (t:4772e289), the caption in Welsh
and English before the section ('Dehongli', 'Interpretation', then '2.'). The direction comes from anchor
captions only: 'Definition' owns the section that says 'means'.
"""
from compiler.frontends.pdffam.adapter import build

PK = """THE BANK OF KHYBER ACT, 1991

1.

(1) This Act may be called the Bank of Khyber Act, 1991.

(2)

It extends to the whole of the Province of the Khyber Pakhtunkhwa.

(3)

It shall come into force at once.

Overriding
clause.

2.
This Act shall have effect notwithstanding anything contained in any other law for
the time being in force.

Definition
.

3.

In this Act, unless there is anything repugnant in the subject or context:
“Bank” means Bank of Khyber established under this Act;
“Board” means the Board of Directors of the Bank.

Establishment
and incorporation.

4.
There shall be established a Bank to be called the Bank of Khyber.

Head Office.

5.
The Head Office of the Bank shall be at Peshawar.
"""

WLS = """WELSH SUBORDINATE
LEGISLATION

2026 No. 204

ROAD TRAFFIC

The A4076 Trunk Road (Hamilton
Terrace, Milford Haven,
Pembrokeshire) (Temporary
Prohibition of Vehicles) (No. 2)
Order 2026

Made

26 November 2026

The Welsh Ministers, therefore, in exercise of the
powers conferred upon them by section 16A of the
Road Traffic Regulation Act 1984, make this
Order.

Title and commencement

1. The title of this Order is the A4076 Trunk Road
(Hamilton Terrace, Milford Haven, Pembrokeshire)
(Temporary Prohibition of Vehicles) (No. 2) Order
2026 and this Order comes into force on 5 December
2026.

Dehongli

Interpretation

2. In this Order—
“exempted vehicle” (“cerbyd esempt”) means any vehicle being used for police, fire or
ambulance services purposes.

Prohibition

3. No person may cause or permit any vehicle to proceed in the length of road.

Cymhwyso

Application

4. Article 3 does not apply to any exempted vehicle.

Revocation

5. The maximum duration of this Order is 18 months.
"""


def captions(text):
    b = text.encode()
    root, st = build(b, [[1, 0, len(b)]])
    out = []

    def walk(n):
        if n.kind == "provision":
            hs = [c for c in n.children if c.kind == "heading" and c.ext.get("role") == "caption"]
            words = [" ".join(b[a:z].decode() for a, z in sorted(h.lines)) for h in hs]
            out.append((n.label, words))
        for c in n.children:
            walk(c)
    walk(root)
    return out, root, b


def test_margin_note_before_the_number_is_the_next_sections_caption():
    caps, root, b = captions(PK)
    assert caps == [("1.", []), ("2.", ["Overriding clause."]), ("3.", ["Definition ."]),
                    ("4.", ["Establishment and incorporation."]), ("5.", ["Head Office."])]

    def own(n):
        sp = n.span()
        words = b[sp[0]:sp[1]].decode()
        for c in n.children:
            if c.kind == "heading":
                a, z = c.span()
                words = words.replace(b[a:z].decode(), "")
        return words
    sections = {n.label: n for n in root.children if n.kind == "provision"}
    assert not own(sections["1."]).rstrip().endswith("clause.")
    assert "means" in own(sections["3."])


def test_parallel_caption_in_two_languages():
    caps, _, _ = captions(WLS)
    assert caps == [("1.", []), ("2.", ["Dehongli Interpretation"]), ("3.", ["Prohibition"]),
                    ("4.", ["Cymhwyso Application"]), ("5.", ["Revocation"])]


def test_no_anchor_no_direction():
    # the same layout without a 'Definition'/'Short title' anchor: which section a note belongs to is unknown
    text = PK.replace("Definition\n.", "Bank terms\n.").replace("may be called", "is")
    caps, _, _ = captions(text)
    assert all(not words for _, words in caps)
