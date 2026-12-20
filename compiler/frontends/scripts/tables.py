"""Local word tables of the scripts family. Each entry is read exactly; anything else is unknown.

DESIGNATORS: native designation word -> (node kind, address step word). Step words follow the Decisions
tab (art, sec, par, chp, pt, sch, ann, suppl); subsec, item and note are proposed for words with no
step there yet (to be confirmed)."""

# Latin ordinal words after a number (kept in full and attached: 100bis).
LATIN_ORD = ("bis", "ter", "quater", "quinquies", "sexies", "septies", "octies", "novies", "nonies",
             "decies", "undecies", "duodecies", "terdecies", "quaterdecies", "quinquiesdecies")

# Thai ordinal suffixes (Pali/Sanskrit numerals) -> Latin ordinal words.
TH_ORD = {"\u0e17\u0e27\u0e34": "bis", "\u0e15\u0e23\u0e35": "ter", "\u0e08\u0e31\u0e15\u0e27\u0e32": "quater",
          "\u0e40\u0e1a\u0e0d\u0e08": "quinquies", "\u0e09": "sexies", "\u0e2a\u0e31\u0e15\u0e15": "septies",
          "\u0e2d\u0e31\u0e0f\u0e10": "octies", "\u0e19\u0e27": "novies", "\u0e17\u0e28": "decies"}

# Arabic repeated (bis). Several printed spellings, all exact.
AR_BIS = ("\u0645\u0643\u0631\u0631", "\u0645\u0643\u0631\u0631\u0627", "\u0645\u0643\u0631\u0631\u0627\u064b",
          "\u0645\u0643\u0631\u0631\u064b\u0627", "\u0645\u0643\u0631\u0631\u0629")

# Arabic ordinal words (definite, both genders), alef-normalised (see labels._ar_norm).
_AR_UNITS = [("\u0627\u0644\u0627\u0648\u0644\u064a", "\u0627\u0644\u0627\u0648\u0644"),
             ("\u0627\u0644\u062b\u0627\u0646\u064a\u0629", "\u0627\u0644\u062b\u0627\u0646\u064a"),
             ("\u0627\u0644\u062b\u0627\u0644\u062b\u0629", "\u0627\u0644\u062b\u0627\u0644\u062b"),
             ("\u0627\u0644\u0631\u0627\u0628\u0639\u0629", "\u0627\u0644\u0631\u0627\u0628\u0639"),
             ("\u0627\u0644\u062e\u0627\u0645\u0633\u0629", "\u0627\u0644\u062e\u0627\u0645\u0633"),
             ("\u0627\u0644\u0633\u0627\u062f\u0633\u0629", "\u0627\u0644\u0633\u0627\u062f\u0633"),
             ("\u0627\u0644\u0633\u0627\u0628\u0639\u0629", "\u0627\u0644\u0633\u0627\u0628\u0639"),
             ("\u0627\u0644\u062b\u0627\u0645\u0646\u0629", "\u0627\u0644\u062b\u0627\u0645\u0646"),
             ("\u0627\u0644\u062a\u0627\u0633\u0639\u0629", "\u0627\u0644\u062a\u0627\u0633\u0639"),
             ("\u0627\u0644\u0639\u0627\u0634\u0631\u0629", "\u0627\u0644\u0639\u0627\u0634\u0631")]
AR_ORD = {}
for _i, (_f, _m) in enumerate(_AR_UNITS, 1):
    AR_ORD[_f] = AR_ORD[_m] = _i
# 11..19: al-hadiya ashrata, al-thaniya ashrata, ... (ashar / ashrata)
_AR_11 = ("\u0627\u0644\u062d\u0627\u062f\u064a\u0629", "\u0627\u0644\u062d\u0627\u062f\u064a")
_AR_TEEN = ("\u0639\u0634\u0631\u0629", "\u0639\u0634\u0631")
_AR_TENS = {"\u0627\u0644\u0639\u0634\u0631\u0648\u0646": 20, "\u0627\u0644\u062b\u0644\u0627\u062b\u0648\u0646": 30,
            "\u0627\u0644\u0627\u0631\u0628\u0639\u0648\u0646": 40, "\u0627\u0644\u062e\u0645\u0633\u0648\u0646": 50}
for _t in _AR_TEEN:
    for _w in _AR_11:
        AR_ORD[_w + " " + _t] = 11
    for _i, (_f, _m) in enumerate(_AR_UNITS[1:9], 2):
        AR_ORD[_f + " " + _t] = AR_ORD[_m + " " + _t] = 10 + _i
for _tw, _tv in _AR_TENS.items():
    AR_ORD[_tw] = _tv
    for _w in _AR_11:                                   # al-hadiya wa-l-ishrun
        AR_ORD[_w + " \u0648" + _tw[0:]] = _tv + 1
    for _i, (_f, _m) in enumerate(_AR_UNITS[1:9], 2):
        AR_ORD[_f + " \u0648" + _tw] = AR_ORD[_m + " \u0648" + _tw] = _tv + _i

# Dhivehi cardinal stems used before -vana (ordinal): 1..20.
DV_NUM = {"\u0787\u07ac\u0787\u07b0": 1, "\u078b\u07ac": 2, "\u078c\u07a8\u0782\u07b0": 3,
          "\u0780\u07a6\u078c\u07a6\u0783\u07aa": 4, "\u078a\u07a6\u0790\u07b0": 5, "\u0780\u07a6": 6,
          "\u0780\u07a6\u078c\u07b0": 7, "\u0787\u07a6\u0781\u07b0": 8, "\u0782\u07aa\u0788\u07a6": 9,
          "\u078b\u07a8\u0780\u07a6": 10, "\u0787\u07ac\u078e\u07a7\u0783\u07a6": 11,
          "\u0784\u07a7\u0783\u07a6": 12, "\u078c\u07ad\u0783\u07a6": 13, "\u0790\u07a7\u078b\u07a6": 14,
          "\u078a\u07a6\u0782\u07a6\u0783\u07a6": 15, "\u0790\u07af\u0785\u07a6": 16,
          "\u0790\u07a6\u078c\u07a7\u0783\u07a6": 17, "\u0787\u07a6\u0781\u07a7\u0783\u07a6": 18,
          "\u0782\u07a6\u0788\u07a7\u0783\u07a6": 19, "\u0788\u07a8\u0780\u07a8": 20}
DV_VANA = "\u0788\u07a6\u0782\u07a6"
# Thaana letters in the order used as enumerators (h, sh, n, r, b, lh, k, a, v, m, f, dh, th, l, g, gn, s, d, z, t, y, p, j, ch)
DV_LETTERS = "\u0780\u0781\u0782\u0783\u0784\u0785\u0786\u0787\u0788\u0789\u078a\u078b\u078c\u078d\u078e\u078f\u0790\u0791\u0792\u0793\u0794\u0795\u0796\u0797"

# ---- cycle 12: Lao, Mongolian, Ethiopic number words (read exactly; anything else is unknown) ----
# Lao cardinal words used as article numbers (\u0ea1\u0eb2\u0e94\u0e95\u0eb2\u0e8a\u0eb2\u0ea7\u0eaa\u0eb5\u0ec8 = 24). 20 is \u0e8a\u0eb2\u0ea7; 1 after a ten is \u0ec0\u0ead\u0eb1\u0e94.
LO_UNITS = {"\u0edc\u0eb6\u0ec8\u0e87": 1, "\u0eaa\u0ead\u0e87": 2, "\u0eaa\u0eb2\u0ea1": 3, "\u0eaa\u0eb5\u0ec8": 4, "\u0eab\u0ec9\u0eb2": 5, "\u0eab\u0ebb\u0e81": 6, "\u0ec0\u0e88\u0eb1\u0e94": 7, "\u0ec1\u0e9b\u0e94": 8, "\u0ec0\u0e81\u0ebb\u0ec9\u0eb2": 9}
LO_TEN, LO_TWENTY, LO_HUNDRED, LO_ONE_AFTER_TEN = "\u0eaa\u0eb4\u0e9a", "\u0e8a\u0eb2\u0ea7", "\u0eae\u0ec9\u0ead\u0e8d", "\u0ec0\u0ead\u0eb1\u0e94"
# Lao ligatures written as two letters (\u0eab\u0e99 for \u0edc, \u0eab\u0ea1 for \u0edd): folded for lookup only.
LO_FOLD = (("\u0eab\u0e99", "\u0edc"), ("\u0eab\u0ea1", "\u0edd"))

# Mongolian ordinal words before \u0411\u04ae\u041b\u042d\u0413 / \u0425\u042d\u0421\u042d\u0413 (upper case; lookup upper-cases the printed word).
MN_ORD = {"\u041d\u042d\u0413\u0414\u04ae\u0413\u042d\u042d\u0420": 1, "\u0425\u041e\u0401\u0420\u0414\u0423\u0413\u0410\u0410\u0420": 2, "\u0413\u0423\u0420\u0410\u0412\u0414\u0423\u0413\u0410\u0410\u0420": 3, "\u0414\u04e8\u0420\u04e8\u0412\u0414\u04ae\u0413\u042d\u042d\u0420": 4, "\u0422\u0410\u0412\u0414\u0423\u0413\u0410\u0410\u0420": 5,
          "\u0417\u0423\u0420\u0413\u0410\u0414\u0423\u0413\u0410\u0410\u0420": 6, "\u0417\u0423\u0420\u0413\u0410\u0410\u0414\u0423\u0413\u0410\u0410\u0420": 6, "\u0414\u041e\u041b\u0414\u0423\u0413\u0410\u0410\u0420": 7, "\u041d\u0410\u0419\u041c\u0414\u0423\u0413\u0410\u0410\u0420": 8, "\u0415\u0421\u0414\u04ae\u0413\u042d\u042d\u0420": 9,
          "\u0410\u0420\u0410\u0412\u0414\u0423\u0413\u0410\u0410\u0420": 10, "\u0425\u041e\u0420\u042c\u0414\u0423\u0413\u0410\u0410\u0420": 20, "\u0413\u0423\u0427\u0414\u0423\u0413\u0410\u0410\u0420": 30, "\u0414\u04e8\u0427\u0414\u04ae\u0413\u042d\u042d\u0420": 40, "\u0422\u0410\u0412\u042c\u0414\u0423\u0413\u0410\u0410\u0420": 50}
# Tens before a unit ordinal: \u0410\u0420\u0412\u0410\u041d \u041d\u042d\u0413\u0414\u04ae\u0413\u042d\u042d\u0420 = 11, \u0425\u041e\u0420\u0418\u041d \u0417\u0423\u0420\u0413\u0410\u0414\u0423\u0413\u0410\u0410\u0420 = 26.
MN_TENS = {"\u0410\u0420\u0412\u0410\u041d": 10, "\u0425\u041e\u0420\u0418\u041d": 20, "\u0413\u0423\u0427\u0418\u041d": 30, "\u0414\u04e8\u0427\u0418\u041d": 40, "\u0422\u0410\u0412\u0418\u041d": 50}

# Ethiopic numerals (category No, additive): \u1369..\u1371 1..9, \u1372..\u137a 10..90, \u137b 100.
ET_UNITS = {chr(0x1369 + i): i + 1 for i in range(9)}
ET_TENS = {chr(0x1372 + i): 10 * (i + 1) for i in range(9)}
ET_HUNDRED = "\u137b"
