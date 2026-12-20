"""Armenian government decisions (am-egov units): decision formula, one-dot full stop, quoted points, signature."""
from compiler.frontends.pdffam.adapter import build

HEAD = """ՀԱՅԱՍՏԱՆԻ ՀԱՆՐԱՊԵՏՈՒԹՅԱՆ ԿԱՌԱՎԱՐՈՒԹՅՈՒՆ
Ո Ր Ո Շ ՈՒ Մ
8 հոկտեմբերի 2026 թվականի N 1454 - Ն
ՀԱՅԱՍՏԱՆԻ ՀԱՆՐԱՊԵՏՈՒԹՅԱՆ ԿԱՌԱՎԱՐՈՒԹՅԱՆ 2007 ԹՎԱԿԱՆԻ ՀՈԿՏԵՄԲԵՐԻ 4-Ի N 1268-Ն ՈՐՈՇՄԱՆ ՄԵՋ ՓՈՓՈԽՈՒԹՅՈՒՆ
Ղեկավարվելով «Նորմատիվ իրավական ակտերի մասին» օրենքի 33-րդ և 34-րդ հոդվածներով՝ Հայաստանի Հանրապետության կառավարությունը ո ր ո շ ու մ
"""
SIGN = """ՀԱՅԱՍՏԱՆԻ ՀԱՆՐԱՊԵՏՈՒԹՅԱՆ
ՎԱՐՉԱՊԵՏ
Ն. ՓԱՇԻՆՅԱՆ
Երևան
08.10.2026
"""


def layout(text):
    data = text.encode()
    root, st = build(data, [(1, 0, len(data))])
    return [(c.kind, c.label, data[slice(*c.span())].decode()) for c in root.children], st


def test_points_after_spaced_formula_and_signature():
    rows, st = layout(HEAD + "1. Հայաստանի Հանրապետության կառավարության որոշման մեջ կատարել փոփոխություն։\n"
                      "2. Սույն որոշումն ուժի մեջ է մտնում պաշտոնական հրապարակմանը հաջորդող օրվանից։\n" + SIGN)
    assert not st.get("shallow")
    assert [l for k, l, s in rows if k == "provision"] == ["1.", "2."]
    sig = [s for k, l, s in rows if k == "signature"]
    assert len(sig) == 1 and sig[0].startswith("ՀԱՅԱՍՏԱՆԻ ՀԱՆՐԱՊԵՏՈՒԹՅԱՆ\nՎԱՐՉԱՊԵՏ") and "08.10.2026" in sig[0]
    assert all("ՎԱՐՉԱՊԵՏ" not in s for k, l, s in rows if k == "provision")


def test_one_dot_full_stop_and_points_in_guillemets():
    rows, st = layout(HEAD + "է.\n1․ Որոշման հավելվածը լրացնել հետևյալ բովանդակությամբ կետերով՝\n"
                      "«\n1. Ֆիզիկական անձի հաշվառման համարը\n2. Ֆիզիկական անձի անունը, ազգանունը\n"
                      "3. Ֆիզիկական անձի բնակության վայրի հասցեն\n»։\n"
                      "2. Սույն որոշումն ուժի մեջ է մտնում պաշտոնական հրապարակմանը հաջորդող օրվանից։\n" + SIGN)
    provs = [(l, s) for k, l, s in rows if k == "provision"]
    assert [l for l, s in provs] == ["1․", "2."]
    assert "3. Ֆիզիկական" in provs[0][1]


def test_title_and_rule_in_heading():
    rows, st = layout(HEAD.replace("ՀԱՅԱՍՏԱՆԻ ՀԱՆՐԱՊԵՏՈՒԹՅԱՆ ԿԱՌԱՎԱՐՈՒԹՅԱՆ 2007", "ՀԱՅԱՍՏԱՆԻ ՀԱՆՐԱՊԵՏՈՒԹՅԱՆ ԿԱՌԱՎԱՐՈՒԹՅԱՆ 2007\nԿԱՏԱՐԵԼՈՒ ՄԱՍԻՆ\n------------------\nՀԱՅԱՍՏԱՆԻ").replace("ՀԱՅԱՍՏԱՆԻ ՀՈԿՏԵՄԲԵՐԻ", "ՀՈԿՏԵՄԲԵՐԻ")
                      + "1. Որոշման մեջ կատարել փոփոխություն։\n2. Սույն որոշումն ուժի մեջ է մտնում։\n" + SIGN)
    head = [s for k, l, s in rows if k == "heading"]
    assert len(head) == 1 and head[0].rstrip().endswith("------------------")
    assert [k for k, l, s in rows][:3] == ["heading", "preamble", "provision"]


def test_single_point_and_place_above_signature():
    rows, st = layout(HEAD + "է.\n1. Որոշումը լրացնել հետևյալ բովանդակությամբ 2-րդ կետով՝\n"
                      "«2. Սույն որոշման գործողությունը չի տարածվում մարզիկների վրա։»։\n"
                      "Երևան\n" + SIGN.replace("Երևան\n", ""))
    assert [l for k, l, s in rows if k == "provision"] == ["1."]
    sig = [s for k, l, s in rows if k == "signature"]
    assert len(sig) == 1 and sig[0].startswith("Երևան\nՀԱՅԱՍՏԱՆԻ")


def test_subject_line_before_point_one():
    text = HEAD.replace(" ո ր ո շ ու մ\n", "\n") + ("1. Հայաստանի\nՀանրապետության կառավարության որոշման մեջ կատարել փոփոխություն։\n"
                                                    "ո ր ո շ ու մ\nէ.\n2. Սույն որոշումն ուժի մեջ է մտնում։\n" + SIGN)
    rows, st = layout(text)
    assert [l for k, l, s in rows if k == "provision"] == ["1.", "2."]


def test_guillemet_rule_is_armenian_only():
    from compiler.frontends.pdffam.adapter import _armenian
    ua = ["ПОСТАНОВА", "від 1 січня 2026 р. № 1", "Кабінет Міністрів України постановляє:", "1. Внести зміни:"]
    assert not _armenian([(0, 0, t) for t in ua])
    assert _armenian([(0, 0, t) for t in HEAD.splitlines()])


def test_repeated_amending_line_is_not_a_running_head():
    pages, text = [], ""
    for n in range(1, 5):
        page = ("ա. 7-րդ կետի «Հղումներ նորմատիվ իրավական ակտերին» սյունակում ««3»,\n"
                + "կետ 510» բառերը փոխարինել ««3», կետ 541» բառերով,\n" * 3
                + "ա. 7-րդ կետի «Հղումներ նորմատիվ իրավական ակտերին» սյունակում ««3»,\n" + str(n) + "\n")
        pages.append((n, len(text.encode()), len((text + page).encode())))
        text += page
    data = (HEAD + "է.\n1. Որոշման մեջ կատարել հետևյալ փոփոխությունները՝\n").encode()
    off = len(data)
    data += text.encode() + "2. Սույն որոշումն ուժի մեջ է մտնում։\n".encode() + SIGN.encode()
    pm = [(1, 0, off)] + [(n + 1, off + a, off + b) for n, a, b in pages]
    pm[-1] = (pm[-1][0], pm[-1][1], len(data))
    root, st = build(data, pm)
    kinds = []
    def walk(nd):
        for c in nd.children:
            if c.kind == "furniture":
                kinds.append(data[slice(*c.span())].decode().strip())
            walk(c)
    walk(root)
    assert all(k.isdigit() for k in kinds), kinds
