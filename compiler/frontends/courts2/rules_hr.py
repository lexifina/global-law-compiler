"""Section rules for the Vrhovni sud Republike Hrvatske (hr-vsrh) texts.

Blocks. Header: REPUBLIKA HRVATSKA, the court, "Z A G R E B", "Broj: …", the letter-spaced title
(P R E S U D A / R J E Š E N J E) and "U IME REPUBLIKE HRVATSKE". The panel paragraph
("Vrhovni sud … u vijeću …") starts the facts. The operative part runs from the letter-spaced
"presudio je" / "riješio je" to "Obrazloženje", which starts the reasoning; the place-date and
signature lines close the reasoning. "IZDVOJENO MIŠLJENJE" starts a separate opinion."""
import re
from .common import sections_from_starts, first, last, caps_line, sp

MODE = "block"
OPER = r"^(" + "|".join(sp(w) for w in ("presudio je", "riješio je", "presudio i riješio je",
                                         "presudio je i riješio je", "presudio je i rješio je",
                                         "odlučio je", "r i j e š i o  j e")) + r")\s*:?\s*$"
REASON = r"^" + sp("Obrazloženje") + r"\s*:?\s*$"
SIGN = re.compile(r"^(U Zagrebu,|Predsjedni(k|ca) vijeća|Sud(ac|kinja)\b|Zapisničar|.{3,80},\s*v\.\s*r\.?$|.{3,80}\s+v\.\s?r\.?$)")
# FX10 (V14 HR-1): the case number printed at each page break ("I Kr 362/1990-3", "Rev 637/2019-2-1") and a
# dash-enclosed page number are page furniture: a sentence they cut joins around them
RUNNING = re.compile(r"(?:[IVX]{1,4}(?:[ \t-]+\d{1,2})?[ \t-]+)?[A-ZŠŽČĆĐ][A-Za-zšžčćđ]{0,5}(?:[ \t]+[A-ZŠŽČĆĐ]{2,6})?"
                     r"(?:-[A-Za-zšžčćđ]{1,5})?[ \t-]?\d{1,6}/\d{2,4}(?:[ \t]*-[ \t]*\d{1,3}){0,3}\.?"
                     r"|[-–][ \t]*\d{1,4}[ \t]*[-–]")


# a number announced at a line end ("broj:", "br.") continues into the next line ("P-994/95", "53/91)"; ACC5 HR)
JOIN_HANG = re.compile(r"(?:\bbroj|\bbr\.)[ \t]*:?$|\b(?:i|u|na|za|od|do|s|sa|o|po|prema|iz|te|kao|ili|da|se|je|su|što|"
                       r"koji|koja|koje|kojim|kojom|članka|čl\.|st\.|toč\.|točke|stavka|zakona|dana|godine od|"
                       r"iznosu|iznosa)$")

# FX10c (R-HR b9eb6681 draws 7, 17, 24): a citation broken across a line or a blank line continues there. After a
# citation abbreviation the next line opens with the provision's number ("čl. 23. st." / "3. ZPP-a.", "st. 1. al." /
# "1. ZPP-a"), which is not a list label; after the provision's number it opens with the act ("čl. 397. st. 3." /
# "ZKP trebalo je ...", "st. 1." / "Zakona o parničnom postupku"); an enumeration of numbers runs on ("točaka 6., 7.,"
# / "8., 10. i 12. ZPP"); a date broken after its month runs on to its year ("od 19. svibnja" / "2008., br. ...").
CITE_ABBR = re.compile(r"\b(?:čl|st|toč|t|al|podst|odl|alin|čest|zem|kčbr|k\.č)\.$|\b(?:članka|članku|članak|stavka|stavku|stavak|točke|"
                       r"točki|točka|točaka|alineje|podstavka)$")
CITE_NUM = re.compile(r"\b(?:čl|st|toč|t|al|podst|alin|članka|stavka|točke|točaka)\.?\s*\d{1,4}\.(?:[a-z]\.?)?$")
CITE_ACT = re.compile(r"(?![IVXLC]{1,6}\b)[A-ZŠŽČĆĐ]{2,8}(?:/\d{2})?(?:-[a-zšžčćđ]{1,4})?(?=[\s,.;:)]|$)|(?:Zakona|Ustava|Konvencije|"
                      r"Kaznenog|Pravilnika|Uredbe|Kolektivnog|Obiteljskog|Ovršnog|Stečajnog)\s")
GAZETTE_RUN = re.compile(r"\d{1,4}/\d{1,4}(?:,\s*|\s+i\s+)\d{1,4}/\d{1,4}")   # also parcel numbers 2036/8 i 2036/3
CONT_ACR = re.compile(r"(?![IVXLC]{1,6}\b)[A-ZŠŽČĆĐ]{2,6}(?:-[a-zšžčćđ]{1,4})?\s+[a-zšžčćđ]")
MONTH = re.compile(r"\b(?:siječnja|veljače|ožujka|travnja|svibnja|lipnja|srpnja|kolovoza|rujna|listopada|studenoga|"
                   r"studenog|prosinca)$")


def JOIN_CONT(prev, nxt):
    """TRIAGE1 HR: a date broken after its day ("od 18." / "1. 2003. godine") continues on the next line; FX10c: a
    citation, a run of numbers or a date broken after its month continues on the next line (CITE_ABBR above)."""
    if re.search(r"\b\d{1,2}\.$", prev) and re.match(r"\d{1,2}\.\s*\d{4}\.|\d{4}\.", nxt):
        return True
    if CITE_ABBR.search(prev):
        return re.match(r"\d{1,4}\.(?:[a-z]\.?)?(?:[\s,]|$)", nxt) is not None
    if CITE_NUM.search(prev):
        return (re.match(r"\d{1,4}\.(?:,|\s+(?:i|ili|do|te)\s+\d)", nxt) is not None
                or (CITE_ACT.match(nxt) is not None and not caps_line(nxt.split("\n", 1)[0], 200)))
    if re.search(r"\d\.,$", prev):
        return re.match(r"\d{1,4}\.(?:,|\s+(?:i|ili|do)\s+\d)", nxt) is not None
    if MONTH.search(prev) or re.search(r"\b\d{1,2}\s\d{1,2}$", prev):
        return re.match(r"\d{4}\.", nxt) is not None
    if not re.search(r"[.:;!?]$", prev) and GAZETTE_RUN.match(nxt):
        return True     # a run of gazette numbers never opens a sentence ("105/04, 84/05," / "71/06, 110/07 i 152/08")
    if re.search(r"[a-zšžčćđ]$", prev):
        # a sentence running on into an acronym or an amount ("Nezavisni sindikat" / "HEP-a kojeg ...", "jedna" /
        # "PVC vrećica ...", "za crninu" / "323,20 dinara ...")
        return (CONT_ACR.match(nxt) is not None and not caps_line(nxt.split("\n", 1)[0], 200)
                or re.match(r"\d{1,3}(?:\.\d{3})*,\d{2}\s", nxt) is not None)
    return False
JOIN_LIST_STOP = True
JOIN_CUTS = True   # FX10: common.join_cuts joins the sentences the held text breaks


def page_furniture(t):
    return RUNNING.fullmatch(t.strip()) is not None


# FX10c (R-HR b9eb6681 draw 23): the place-date line may be printed without the comma ("U Zagrebu 31. listopada 2008.")
PLACE_DATE = re.compile(r"(?:U\s+)?Zagreb(?:u)?\s*,?\s*(?:dana\s+)?\d{1,2}\.\s*[^\n]{3,25}\d{4}\.?(?:\s*godine\.?)?$")
ESIGN = re.compile(r"(?:Dokument je elektronički potpisan|Vjerodostojnost dokumenta|unosom gore navedenog|https?://\S*pravosudje|"
                   r"Predsjedni(?:k|ca) vijeća\s*:?$|Sud(?:ac|kinja)\s*:?$|Zapisničar(?:ka)?\s*:?$)")
TYPES = {"presuda": "judgment", "rješenje": "order", "presuda i rješenje": "judgment"}
# FX10c (R-HR b9eb6681 draws 10, 14): a signer's caption, letter-spaced or not ("S U D A C", "Predsjednik vijeća:"),
# is a signature line of the closing block, never a heading
SIGN_LABEL = re.compile(r"^(?:" + "|".join(sp(w) for w in ("Predsjednik vijeća", "Predsjednica vijeća", "Sudac pojedinac",
                                                              "Sutkinja pojedinac", "Sudac", "Sutkinja", "Sudac izvjestitelj",
                                                              "Zapisničar", "Zapisničarka", "Član vijeća")) + r")\s*:?\s*$",
                        re.I)
# FX10c (R-HR b9eb6681 draws 14, 23): the appeal notice ("Pouka o pravnom lijeku:", "Pravna pouka:") and the distribution
# caption ("Presuda se dostavlja:") printed after the signatures are captions over their own text, not signature lines
NOTICE = re.compile(r"(?:Pouka o pravnom lijeku|Pravna pouka|Uputa o pravnom lijeku|Dna|DNA|Dostaviti|(?:Presuda|Rješenje|Odluka) se "
                    r"dostavlja)\s*:?\s*$", re.I)
# FX10c (R-HR b9eb6681 draw 8): a reasoning sub-heading names the appeal or the question the next paragraphs answer
# ("U odnosu na reviziju tuženika glede ...", "Na žalbu optuženika zbog odluke o kazni", "Glede bitnih povreda ...") on a
# line of its own with no end stop and no clause
TOPIC = re.compile(r"(?:U odnosu na|Glede|Na žalb[ue]|O žalb(?:i|ama)|Na reviziju|O reviziji|Odluka po službenoj dužnosti|"
                   r"Povodom|Što se tiče|U pogledu|Vezano (?:uz|za)|U povodu)\b")
TOPIC_NOT = re.compile(r"\s(?:je|su|nije|nisu|će|bi|ne)\s|=|(?:\b(?:čl|st|toč|t|br|al|god|tj|npr|dr|opt)\.|\d[\d.,/]*\.?|[-–,])$")


def topic_heading(us, i):
    t = us[i][2].strip()
    if not (0 < i < len(us) - 1) or "\n" in t or not 12 <= len(t) <= 200 or len(t.split()) < 3 or not TOPIC.match(t):
        return False
    if t[-1] in ".;:!?…\"“”'»" or TOPIC_NOT.search(t):
        return False
    p, nx = us[i - 1][2].rstrip(), us[i + 1][2].lstrip()
    return bool(p) and p[-1] in ".;:!?\"”)" and len(nx) >= 40 and nx[:1].isupper() and not caps_line(nx.split("\n")[0], 200)


def classify(us, data, rec):
    n = len(us)
    op = first(us, OPER)
    rs = first(us, REASON, (op or 0) + 1)
    fa = first(us, r"^Vrhovni sud\b.{0,200}\bu (vijeću|senatu)\b", 1, op)
    if fa is None:
        fa = first(us, r"^Vrhovni sud\b", 1, op) if op is not None else None
    oo = first(us, r"^" + sp("IZDVOJENO MIŠLJENJE"), (rs or op or 0) + 1)
    if op is None and rs is None:
        return dict(labels=[("body", "paragraph")] * n, official_ids=[], parties=[])
    secs = sections_from_starts(n, [(0, "header"), (fa, "facts"), (op, "operative_part"), (rs, "reasoning"),
                                    (oo, "opinion")])
    labels, ids = [], []
    # FX10 (TRIAGE1 HR closing): the closing block opens at the place-date line ("Zagreb, 10. rujna 2024.", "U Zagrebu,
    # 8. svibnja 2024.") near the end; it and what follows in the same section (the signers' captions and names, "v.r.",
    # the e-signature and verification footer) are signature lines
    close = None
    for j in range(n - 1, max(-1, n - 40), -1):
        if secs[j] in ("reasoning", "opinion", "operative_part") and PLACE_DATE.match(us[j][2].strip()):
            close = j
            break
    notice = False
    for i, (s, e, t) in enumerate(us):
        sec, k = secs[i], "paragraph"
        tail = sec in ("reasoning", "opinion", "operative_part") and (i > n - 15 or close is not None and i >= close)
        if tail and NOTICE.match(t.strip()):
            # FX10c (R-HR 591bf18a draws 13, 23, 30): the appeal notice / distribution caption after the signatures and
            # its text are notes: neither signature lines nor counted reasoning text
            k, notice = "note", True
        elif tail and notice and not (SIGN_LABEL.match(t.strip()) or ESIGN.match(t.strip()) or SIGN.match(t)):
            k = "note"
        elif sec == "header":
            k = "heading" if caps_line(t, 80) else "note"
            # the id is kept only when a space separates it from the label: in "Broj:I Kž-374/1990-3"
            # the printed token is "Broj:I", so the docket is not a whole token of the text
            m = re.match(r"^Broj:\s+(\S.*\S|\S)$", t)
            if m and not ids and "\n" not in m.group(1):
                ids.append(("docket", m.group(1)))
        elif (len(t) >= 3 and t[0] in '-–—−' and t[-1] in '-–—−'
              and t[1:-1].strip().isdecimal() and len(t[1:-1].strip()) <= 4):
            k = "note"  # isolated dash-enclosed page number, never arithmetic
        elif ids and t == ids[0][1] and re.search(r"\d+/\d+", t) or page_furniture(t) and "\n" not in t.strip():
            # Running reference: an entire line repeating Broj, not a
            # numbered peer or part of the sentence it interrupts.
            k = "note"
        elif (sec in ("reasoning", "opinion", "operative_part") and (i > n - 12 or close is not None and i >= close)
              and SIGN_LABEL.match(t.strip())):
            k = "signature"
        elif re.match(OPER, t) or re.match(REASON, t) or (caps_line(t, 60) and len(t) < 60):
            k = "heading"
        elif sec in ("reasoning", "opinion", "operative_part") and i > n - 8 and SIGN.match(t):
            k = "signature"
        elif (close is not None and i >= close and sec == secs[close] and len(t) <= 160 and not re.match(OPER, t)
              and not re.match(REASON, t)):
            k = "signature"
        elif sec in ("reasoning", "opinion", "operative_part") and i > n - 20 and ESIGN.match(t.strip()):
            k = "signature"
        elif sec in ("reasoning", "opinion") and (close is None or i < close) and topic_heading(us, i):
            k = "heading"
        if k == "signature":
            notice = False
        labels.append((sec, k))
    return dict(labels=labels, official_ids=ids, parties=[], opinion_type="unspecified")


def decision_type(raw):
    return TYPES.get((raw or "").strip().lower(), "other")
