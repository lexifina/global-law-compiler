"""Section rules for the Danıştay (tr-danistay) texts of the Türk İçtihat Korpusu.

One unit per line. Header: the first line, '"İçtihat Metni" T.C.', "D A N I Ş T A Y", the chamber,
"Esas No :", "Karar No :" and the party lines ("TEMYİZ EDEN (DAVACI) : …"). Facts from the first
of İSTEMİN KONUSU / ÖZETİ, YARGILAMA SÜRECİ or the parties' claim lines; reasoning from
"TÜRK MİLLETİ ADINA"; operative part from "KARAR SONUCU" (else the last "Açıklanan nedenlerle");
a dissent from "KARŞI OY". Names stay exactly as published (often elided as "…")."""
import re
from .common import sections_from_starts, first, last, caps_line

MODE = "line"
JOIN_QUOTE = True  # FX10c (R-TR): common.join_quotes keeps a quotation over several lines in its sentence
JOIN_CUTS = True   # FX10 (V14 TR-1): common.join_cuts joins a sentence the hard line wrap breaks
# the second line of a party's role label printed over two lines ("KARAR DÜZELTME İSTEMİNDE" / "BULUNAN (DAVACI) :")
JOIN_OPEN = "'\u2019"   # TR: a suffix after an apostrophe ("Kanun" / "'un ...") continues the word
PARTY_ANY = re.compile(r"\((?:DAVACI|DAVALI|DAVACILAR|DAVALILAR|MÜDAHİL)\)|^\s*(?:\d{1,2}\s*-\s*)?(?:VEKİL(?:İ|LERİ)|"
                       r"DAVACI\w*|DAVALI\w*|MÜDAHİL\w*|TEMYİZ\s+EDEN\w*|KARŞI\s+TARAF\w*)[^:\n]{0,40}:")
# FX10b (CLS1 TR-party-name-continuation at e34ff1f3): a numbered party line ("2- ... Vergi Dairesi Başkanlığı") or a
# role label with a colon ("TEMYİZ EDEN TARAFLAR : 1- ...", "VEKİLLERİ : Av. ...") also opens a party element
PARTY_HEAD = re.compile(r"^\s*(?:\d{1,2}\s*-|(?:TEMYİZ\s+EDEN\w*|KARŞI\s+TARAF\w*|VEKİL(?:İ|LERİ)|MÜDAHİL\w*|"
                        r"\w+\s+BULUNAN\w*|DAVACI\w*|DAVALI\w*)[^:\n]{0,40}:)")


def PARTY_CONT(prev, nxt):
    """A party line ("X (DAVALI) : name", "2- (DAVACI) ...") whose name runs onto the next header line, which has no
    label of its own (no colon, no role, no number) and is not a section caption."""
    p, q = prev.strip(), nxt.strip()
    if ("\n" in p or "\n" in q or not (PARTY_ANY.search(p) or PARTY_HEAD.match(p)) or ":" in q or PARTY_ANY.search(q)
            or len(q) > 160):
        return False
    if re.match(r"(?:\d{1,2}|[IVX]{1,4})\s*[-.)]", q) or FACTS.match(q) or re.fullmatch(r"[A-ZÇĞİÖŞÜ ]{4,60}", q) and not q.endswith(")"):
        return False
    return bool(re.match(r"[(….A-ZÇĞİÖŞÜa-zçğıöşü]", q))


PARTY_ROLE = re.compile(r"[A-ZÇĞİÖŞÜ][A-ZÇĞİÖŞÜ ]{1,40}\((?:DAVACI|DAVALI|DAVACILAR|DAVALILAR|MÜDAHİL)\)[ \t]*:")
PARTY = re.compile(r"^(?P<label>(?P<lead>TEMYİZ EDEN|Temyiz Eden|Temyiz İsteminde Bulunan|KARŞI TARAF|Karşı Taraf|"
                   r"KARARIN DÜZELTİLMESİNİ İSTEYEN|Kararın Düzeltilmesini İsteyen|"
                   r"DAVACI|DAVALI|İSTEMDE BULUNAN|İstemde Bulunan|MÜDAHİL|Müdahil|Davacı|Davalı)\s*(\((?P<par>[^()]{2,30})\))?)\s*:\s*(?P<name>\S.*)$")
# FX10c (R-TR 7d1cf548, TR-party-role-line-not-party): every printed role label opens a party line, in capitals or mixed
# case (matched on the upper-cased line): TEMYİZ EDEN(LER) (TARAFLAR), KARŞI TARAF, (DİĞER) DAVACI/DAVALI(LAR), DAVALI
# YANINDA MÜDAHİL, [KARAR DÜZELTME / TEMYİZ] İSTEMİNDE BULUNAN(LAR), KARARIN DÜZELTİLMESİNİ İSTEYEN, Kanun Yararına Temyiz
# Eden, a numbered "2- (DAVALI) :" or a bare "(DAVACI) :", and the second line of a label printed over two lines
# ("BULUNAN (DAVACI) :", "İSTEYEN (DAVALI) :"; common.join_cuts joins it to its first line)
_LEADX = (r"(?:KANUN\s+YARARINA\s+)?(?:TEMYİZ\s+EDEN(?:LER)?(?:\s+TARAF(?:LAR)?)?|KARŞI\s+TARAF(?:LAR)?|"
          r"DİĞER\s+DAVA(?:CI|LI)(?:LAR)?|DAVA(?:CI|LI)(?:LAR)?(?:\s+YANINDA\s+MÜDAHİL(?:LER)?)?|MÜDAHİL(?:LER)?|"
          r"(?:KARAR\s+DÜZELTME\s+|TEMYİZ\s+)?İSTEMİNDE\s+BULUNAN(?:LAR)?(?:\s+TARAF(?:LAR)?)?|İSTEMDE\s+BULUNAN(?:LAR)?|"
          r"(?:KARARIN\s+DÜZELTİLMESİNİ\s+)?İSTEYEN(?:LER)?(?:\s+TARAF(?:LAR)?)?|BULUNAN(?:LAR)?|İTİRAZ\s+EDEN(?:LER)?|"
          r"DİĞER(?=\s*\())(?:\s+DAVA(?:CI|LI)(?:LAR)?(?!\s+YANINDA))?")
PARTYX = re.compile(r"^(?P<label>(?:(?:\d{1,2}|[IVX]{1,4})\s*[-.)]\s*)?(?:(?P<lead>" + _LEADX + r")\s*)?"
                    r"(?:\((?P<par>[^()]{2,30})\))?)\s*:\s*(?P<name>\S.*)?$")
PAR_OK = re.compile(r"(?:DAVA(?:CI|LI)(?:LAR)?|MÜDAHİL(?:LER)?)(?:\s+YANINDA(?:\s+MÜDAHİL(?:LER)?)?)?$")
PARTY_ITEM = re.compile(r"^\s*(?P<num>\d{1,2})\s*[-.)]\s*(?P<name>[^\s:].*)$")   # "2- …", "3- ... Vergi Dairesi" under a label
COUNSEL = re.compile(r"^\s*(?:\d{1,2}\s*[-.)]\s*)?VEKİL(?:İ|LERİ)\b")


def next_item(name, num=None):
    """The least number the next item of a numbered party list carries: past the first item number printed in the line
    ("1- …", "1- … 5- …"), past a label numbered 2-, else 1 (the published numbers may skip: "1- ..." / "6- ...")."""
    ns = [int(x) for x in re.findall(r"(?:^|\s|:)(\d{1,2})\s*[-.)]", name or "")]
    return ns[0] + 1 if ns else (num + 1 if num else 1)   # the first: a list printed in two columns ("1- … 5- …")


def lead_role(lead):
    l = re.sub(r"\s+", " ", lead or "")
    if "MÜDAHİL" in l:
        return "intervener"
    if l.startswith(("KARAR DÜZELTME", "KARARIN DÜZELTİLMESİNİ", "İSTEMDE BULUNAN", "İSTEYEN")):
        return "applicant"
    if l.startswith(("TEMYİZ", "KANUN YARARINA", "İSTEMİNDE BULUNAN")):
        return "appellant"
    if l.startswith("KARŞI TARAF"):
        return "respondent"
    if "DAVACI" in l:
        return "claimant"
    if "DAVALI" in l:
        return "defendant"
    return None


ROLE = {"DAVACI": "claimant", "DAVALI": "defendant", "DAVACILAR": "claimant", "DAVALILAR": "defendant",
        "MÜDAHİL": "intervener"}
LEAD = {"TEMYİZ EDEN": "appellant", "TEMYİZ İSTEMİNDE BULUNAN": "appellant", "KARŞI TARAF": "respondent",
        "DAVACI": "claimant", "DAVALI": "defendant", "MÜDAHİL": "intervener", "İSTEMDE BULUNAN": "applicant",
        "KARARIN DÜZELTİLMESİNİ İSTEYEN": "applicant"}
# Matched on the Turkish upper-cased line (i→İ, ı→I, "_"→" "), so mixed-case headings match too.
FACTS = re.compile(r"^(İSTEMİN (KONUSU|ÖZETİ)|İSTEMLERİN[_ ]KONUSU|YARGILAMA SÜRECİ|TEMYİZ EDENİN İDDİALARI|DAVACININ İDDİALARI|DAVA(?:NIN)? KONUSU|"
                   r"TEMYİZ İSTEMİNDE BULUNAN (DAVACININ|DAVALININ|DAVALI İDARENİN) İDDİALARININ ÖZETİ|"
                   r"(DAVALI İDARENİN )?SAVUNMASININ ÖZETİ|SAVUNMANIN ÖZETİ|CEVABIN ÖZETİ|DAVANIN ÖZETİ|"
                   r"DANIŞTAY TETKİK HAKİMİ)")
VERDICT = re.compile(r"(oy ?birliğ|oy ?çokluğ)[^.]*karar ?verildi|karar verildi\.?\s*$", re.I)
HEADLINE = re.compile(r'^(T\.C\.|"?İçtihat Metni|Danıştay \S+ Daire|(Esas|Karar) (No|Yılı|Tarihi)\s*:)')
# a separate vote's caption, alone on its line or followed by ":" and its text: KARŞI OY, AZLIK OYU,
# AYRIŞIK OY (also letter-spaced), with the published (X)/X/XX marks and hyphens around it;
# "GEREKÇEDE KARŞI OY" (dissent on the reasons only) is a concurrence. Matched on the upper-cased line.
_SP = r"\s*"
_W = lambda w: _SP.join(w)
OPCAP = re.compile(r"^[\(\)X\s\-–—]*(?P<g>GEREKÇEDE\s*)?(" + _W("KARŞI") + _SP + _W("OY") + "|" + _W("AZLIK") + _SP
                   + _W("OY") + "|" + _W("AYRIŞIK") + _SP + _W("OY") + r")(\s*U)?(\s*YAZISI)?[\s\(\)X\-–—]*(:|$)")
KARAR_NO = re.compile(r"^Karar No\s*:\s*(\S+)")


def up(t):
    return t.replace("i", "İ").upper()


def first_up(us, rx, lo=0, hi=None):
    for i in range(lo, len(us) if hi is None else min(hi, len(us))):
        if rx.search(up(us[i][2]).replace("_", " ").lstrip()):
            return i
    return None


def classify(us, data, rec):
    n = len(us)
    rs = first(us, r"^TÜRK MİLLETİ ADINA", 1)
    # the dissent is found first: every facts and operative search is bounded before it (a dissent's
    # own "Dava konusu ...", "Açıklanan nedenlerle ..." or "karar verildi" is never the majority's)
    caps = [i for i in range((rs or 0) + 1, n) if OPCAP.match(up(us[i][2]).strip())]
    oo = caps[0] if caps else None
    fa = first_up(us, FACTS, 1, rs if rs is not None else oo)
    hi = oo if oo is not None else n
    op = first(us, r"^KARAR SONUCU", (rs or fa or 0) + 1, hi)
    if op is None and rs is not None:
        op = last(us[:hi], r"^Açıklanan nedenlerle", rs + 1)
    if op is None and (rs is not None or fa is not None):
        # no heading: the dispositive paragraph is the last "... karar verildi" sentence before any dissent
        lo = (rs if rs is not None else fa) + 1
        op = None
        for i in range(lo, oo if oo is not None else n):
            if VERDICT.search(us[i][2]):
                op = i
    if fa is None and rs is None and op is None:
        # short forms without headings (jurisdiction, recusal, conflict rulings; old summaries):
        # header up to the first prose line, reasoning from there, operative from the last verdict line
        rs = next((i for i in range(1, n) if re.search(r"[a-zçğıöşü]{3}", us[i][2])
                   and not HEADLINE.match(us[i][2])), None)
        if rs is not None:
            for i in range(rs + 1, oo if oo is not None else n):
                if VERDICT.search(us[i][2]):
                    op = i
    if fa is None and rs is None and op is None:
        return dict(labels=[("body", "paragraph")] * n, official_ids=[], parties=[])
    secs = sections_from_starts(n, [(0, "header"), (fa, "facts"), (rs, "reasoning"), (op, "operative_part"),
                                    (oo, "opinion")])
    labels, parties, ids = [], [], []
    plist = None     # FX10c: the number the next item of the numbered list of party names must carry, else None
    for i, (s, e, t) in enumerate(us):
        sec, k = secs[i], "paragraph"
        if sec == "header":
            m = PARTY.match(t)
            u = up(t)
            mx = PARTYX.match(u) if m is None and i > 0 and len(u) == len(t) else None
            if mx and not (mx.group("lead") or PAR_OK.match((mx.group("par") or "").strip())):
                mx = None
            if mx and not mx.group("name"):
                # a role label whose names follow as a numbered list ("KARAR DÜZELTME İSTEMİNDE BULUNAN(DAVALI):" / "1- …");
                # the label line itself names nobody, so it stays a note
                plist, mx = 1, None
                labels.append((sec, "note"))
                continue
            mi = PARTY_ITEM.match(t) if m is None and mx is None and plist is not None else None
            if mi and (int(mi.group("num")) < plist or re.match(r"Av\b|Avukat", mi.group("name"))):
                mi = None
            if mx:
                k = "party"
                par = (mx.group("par") or "").strip()
                role = ROLE.get(par) or lead_role(mx.group("lead")) or ("intervener" if "MÜDAHİL" in par else None)
                if par and role in (ROLE.get(par), "intervener" if "MÜDAHİL" in par else 0):
                    a = mx.start("par") + len(mx.group("par")) - len(mx.group("par").lstrip())
                    rs_, re_ = s + len(t[:a].encode()), s + len(t[:a].encode()) + len(t[a:a + len(par)].encode())
                elif role is not None:
                    rs_, re_ = s + len(t[:mx.start("lead")].encode()), s + len(t[:mx.end("lead")].encode())
                else:
                    rs_ = re_ = None
                parties.append((i, s + len(t[:mx.start("name")].encode()), s + len(t.rstrip().encode()), role, rs_, re_))
                lead_num = re.match(r"\s*(\d{1,2})\s*[-.)]", t)   # "2- (DAVALI) : …"
                plist = next_item(mx.group("name"), int(lead_num.group(1)) if lead_num else None)
                labels.append((sec, k))
                continue
            if mi:
                # an item of the numbered list of names under the label ("Temyiz Eden : 1- …" / "2- …" / "3- …"): a party
                # (R-TR TR-numbered-party-list-item-own-node); its role stays unset: the label it shares is in another
                # party node, and a role needs role_raw evidence of its own (K03)
                parties.append((i, s + len(t[:mi.start("name")].encode()), s + len(t.rstrip().encode()), None, None, None))
                labels.append((sec, "party"))
                plist = next_item(t)
                continue
            if ":" in t and not COUNSEL.match(u) or FACTS.match(u.replace("_", " ").lstrip()) or caps_line(t, 60):
                # a new label, a section caption or a heading ends the list; a counsel line under one item ("VEKİLİ :
                # Av. …"), a second counsel line ("Av. …") or the rest of a name keeps it open
                plist = None
            if m and i > 0:
                k = "party"
                b = t.encode()
                lab_e = len(m.group("label").encode())
                ns = len(t[:m.start("name")].encode())
                ne = len(t.rstrip().encode())
                par = (m.group("par") or "").strip()
                role = ROLE.get(up(par)) or LEAD.get(up(m.group("lead")))
                if par and role == ROLE.get(up(par)):
                    raw = m.group("par")
                    start = m.start("par") + len(raw) - len(raw.lstrip())
                    rs_ = s + len(t[:start].encode())
                    re_ = rs_ + len(par.encode())
                else:
                    rs_, re_ = s, s + len(m.group("lead").encode())
                if role is None:
                    rs_ = re_ = None
                parties.append((i, s + ns, s + ne, role, rs_, re_))
                plist = next_item(m.group("name"))
            else:
                k = "heading" if (i == 0 or caps_line(t, 60) or t.startswith('"İçtihat Metni"')) else "note"
                mk = KARAR_NO.match(t)
                if mk and not ids:
                    ids.append(("karar_no", mk.group(1).rstrip(".,;")))
        elif re.match(r"^[^a-zçğıöşü]{2,80}:?$", t) and caps_line(t.rstrip(":"), 80):
            k = "heading"
        labels.append((sec, k))
    types = ["concurrence" if OPCAP.match(up(us[i][2]).strip()).group("g") else "dissent" for i in caps]
    return dict(labels=labels, official_ids=ids, parties=parties, opinion_type="dissent",
                opinion_types=types, breaks=caps[1:])


def order_points(us, i):
    """A typeset order can share a line with its preceding disposition.

    Require the disposition ending AND consecutive labels on both sides.
    An inline court number, article or date is not a subdivision.
    """
    from compiler.frontends.common.item_label import item_label
    from compiler.frontends.common.boundaries import Point
    text = us[i][2]
    if not text[:1].isdecimal() or i+1 == len(us) or ', ' not in text:
        return ()
    label = item_label(text)
    if not label or len(label) > 4 or not label[:-1].isdecimal() or label[-1] != '.':
        return ()
    n = int(label[:-1])
    if item_label(us[i+1][2]) != f'{n+2}.':
        return ()
    before, sep, after = text.partition(f', {n+1}.')
    if (sep and up(before).endswith(('MASINA', 'MESİNE', 'REDDİNE', 'KABULÜNE'))
            and after.lstrip().startswith(('Temyiz ', 'Dava ', 'Dosya', 'Yeniden ', 'Yargılama ', 'Karar'))):
        return (Point(len(before.encode())+2, 'paragraph'),)
    return ()
