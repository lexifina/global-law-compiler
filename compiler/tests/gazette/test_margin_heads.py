"""Margin headings printed before a section's number line (gazette.margin_heads, common.margin_captions).

Real text: Seychelles, Employment (Coronavirus) (Workplace) (Temporary Measures) Regulations, 2022
(2:sc-national-official-gazette acts/regulation/2022/31): each caption sits before '## Regulation N', so the
previous regulation ended with it. It becomes a caption heading before its regulation.
"""
from compiler.frontends.gazette.adapter import layout
from compiler.tests.gazette.test_adapter import bundle, rec

SC = """---
title: Employment (Coronavirus) (Workplace) (Temporary Measures) Regulations, 2022
jurisdiction: SC
---

In exercise of the powers conferred by section 78 of the Employment Act, the Minister makes the
following Regulations —

  Citation

## Regulation 1
1.      These Regulations may be cited as the Employment
(Coronavirus) (Workplace) (Temporary Measures) Regulations, 2022.

  Interpretation

## Regulation 2
2.       In these Regulations, unless the context otherwise requires —

           “close contact” means close contact as specified by the Ministry
           of Health”

  Employee choosing not to be vaccinated

## Regulation 3
3.       Notwithstanding an employer's capacity to adopt differentiated
workplace measures, the employer shall not terminate or threaten the
services of an employee on the basis of his or her vaccination status alone.

  Occupations with the highest COVID-19 risk

## Regulation 4
4.       In a workplace with high risk due to workplace environmental
factors, the employer may stagger break times.
"""


def test_caption_before_the_number_line_leaves_the_previous_regulation():
    lines, _, _, chunks, _ = layout(SC)
    caps = [" ".join(t.strip() for t in lines[c["a"]:c["b"]] if t.strip()) for c in chunks
            if c.get("head_role") == "caption"]
    assert caps == ["Citation", "Interpretation", "Employee choosing not to be vaccinated",
                    "Occupations with the highest COVID-19 risk"]
    regs = [c for c in chunks if not c.get("head_role") and lines[c["a"]].startswith("## Regulation")]
    for c in regs:
        tail = [t.strip() for t in lines[c["a"]:c["b"]] if t.strip()][-1]
        assert tail not in caps
    data = SC.encode()
    b, _ = bundle([(rec("31", unit="2:sc-national-official-gazette"), data)])
    words = [data[n["segments"][0][1]:n["segments"][-1][2]].decode().strip() for n in b.rows("node")
             if n["kind"] == "heading" and (n.get("ext") or {}).get("role") == "caption"]
    assert words[-4:] == caps


def test_one_caption_is_not_a_series():
    # only 'Interpretation' left: one detached line is not evidence of a series
    one = SC.replace("  Citation\n\n", "").replace("  Employee choosing not to be vaccinated\n\n", "") \
            .replace("  Occupations with the highest COVID-19 risk\n\n", "")
    _, _, _, chunks, _ = layout(one)
    assert not any(c.get("head_role") == "caption" for c in chunks)
