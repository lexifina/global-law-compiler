"""Lookup table: CLML element name -> what the adapter does with it.
Actions: ("node", kind) makes a node; "transparent" makes none and passes its children to the parent;
"inline" makes none (its bytes and words belong to the nearest node); "label" makes none (the designation of
the enclosing node). An element not listed becomes an `unparsed` node with a reason (an unmapped feature)."""

KINDS = ("instrument", "division", "provision", "paragraph", "subparagraph", "point", "indent", "heading",
         "preamble", "recital", "enacting_words", "signature", "annex", "table", "row", "cell", "formula", "figure",
         "note", "quote", "editorial", "furniture", "carried", "unparsed",
         "decision", "header", "party", "facts", "reasoning", "operative_part", "opinion")
assert len(KINDS) == 31

MODEL = {}
for k in ("instrument", "division", "annex", "preamble", "quote", "carried", "decision", "header", "facts",
          "reasoning", "operative_part", "opinion"):
    MODEL[k] = "container"
for k in ("provision", "paragraph", "subparagraph", "point", "indent", "recital", "cell"):
    MODEL[k] = "words"
for k in ("heading", "enacting_words", "signature", "note", "editorial", "furniture", "party"):
    MODEL[k] = "leaf"
for k in ("table", "row"):
    MODEL[k] = "table"
for k in ("formula", "figure", "unparsed"):
    MODEL[k] = "opaque"
assert set(MODEL) == set(KINDS)

NODE = {
    "Legislation": "instrument",
    "Metadata": "furniture", "Contents": "furniture",
    "Part": "division", "Chapter": "division", "Pblock": "division", "PsubBlock": "division", "Group": "division",
    "P1": "provision", "P2": "paragraph", "P3": "subparagraph", "P4": "point",
    "P5": "indent", "P6": "indent", "P7": "indent", "ListItem": "point",
    "Schedule": "annex", "Appendix": "annex", "Attachment": "annex",
    "Title": "heading", "Subtitle": "heading", "TitleBlock": "heading", "ContentsTitle": "heading",
    "LongTitle": "heading",
    "PrimaryPrelims": "preamble", "SecondaryPrelims": "preamble",
    "IntroductoryText": "recital", "EnactingText": "enacting_words", "SignedSection": "signature",
    "ExplanatoryNotes": "annex", "EarlierOrders": "annex", "Footnotes": "note", "Footnote": "note",
    "MarginNotes": "note", "MarginNote": "note", "Commentaries": "note", "Commentary": "note",
    "Resources": "note", "Reference": "note", "TableText": "note",
    "Tabular": "table", "tr": "row", "td": "cell", "th": "cell",
    "BlockAmendment": "quote", "BlockExtract": "quote",
    "Figure": "figure", "Image": "figure", "Formula": "formula", "math": "formula",
    # front matter of the prelims: printed, but not enacted words
    "Number": "furniture", "SubjectInformation": "furniture", "MadeDate": "furniture", "LaidDate": "furniture",
    "ComingIntoForce": "furniture", "Correction": "furniture", "Draft": "furniture", "Approved": "furniture",
    "SiftedDate": "furniture", "LaidDraft": "furniture", "DateOfEnactment": "furniture",
    "RoyalPresence": "furniture",
    # publisher note inside explanatory notes (not enacted)
    "Comment": "editorial",
    # entries of a printed table of contents (inside Contents or a quoted Contents)
    "ContentsPart": "furniture", "ContentsChapter": "furniture", "ContentsPblock": "furniture",
    "ContentsItem": "furniture", "ContentsSchedule": "furniture", "ContentsSchedules": "furniture",
    # publisher version list
    "Versions": "furniture", "Version": "furniture",
    # an entry of a key to a formula ("A = ..."): Key is its designation, the ListItem inside is its words
    "KeyListItem": "point",
}
# words added by the publisher, not enacted: an annex whose words go to editorial children (adapter)
EDITORIAL = {"ExplanatoryNotes", "EarlierOrders"}
# Number is a node only in the prelims; elsewhere it is the label of its parent (see adapter).
TRANSPARENT = {"Primary", "Secondary", "Body", "Schedules", "ScheduleBody", "AppendixBody", "EUBody",
               "P1para", "P2para", "P3para", "P4para", "P5para", "P6para", "P7para",
               "P2group", "P3group", "P4group", "P5group", "P6group", "P7group",
               "PrimaryPreamble", "SecondaryPreamble", "UnorderedList", "OrderedList",
               "table", "thead", "tbody", "tfoot", "Attachments",
               # a brace grouping printed items together (Decoration "}"); its items pass to the parent
               "DecoratedGroup", "GroupItem", "KeyList"}
LABEL = {"Pnumber", "Number", "ContentsNumber", "Key"}
# block text that makes a counted unlabelled paragraph when it stands directly in a container
BLOCK = {"P", "Para", "Text", "BlockText"}
INLINE = {"Text", "Para", "P", "BlockText", "Emphasis", "Strong", "Underline", "SmallCaps", "Superior", "Inferior",
          "Citation", "CitationSubRef", "InternalLink", "ExternalLink", "FootnoteRef", "MarginNoteRef",
          "CommentaryRef", "Abbreviation", "Acronym", "Term", "Definition", "Character", "Span", "InlineAmendment",
          "AppendText", "Proviso", "Addition", "Substitution", "Repeal", "Address", "AddressLine", "PersonName",
          "JobTitle", "Department", "DateSigned", "DateText", "Signatory", "Signee", "LSseal", "Uppercase",
          "colgroup", "col", "br", "p", "span", "em", "strong", "sup", "sub", "i", "b", "u", "Include",
          "FragmentTitle", "FragmentNumber", "GroupItemRef", "OtherQualification", "UnorderedList", "OrderedList", "ListItem"}
# elements whose subtree is never searched for nodes because the node they make has no node children
STEP = {  # address step word by kind (provision step words are set by context)
    "division": None, "paragraph": "sub", "subparagraph": "pt", "point": "subpt", "indent": "item",
    "heading": "hd", "preamble": "pre", "recital": "rec", "enacting_words": "enact", "signature": "sig",
    "table": "tbl", "row": "row", "cell": "cell", "formula": "fml", "figure": "fig", "note": "note",
    "quote": "quote", "editorial": "ed", "furniture": "furn", "unparsed": "unp",
}
DIVISION_STEP = {"Part": "part", "Chapter": "chap", "Pblock": "xhd", "PsubBlock": "xhd", "Group": "grp",
                 "P1group": "xhd"}
ANNEX_STEP = {"Schedule": "sch", "Appendix": "app", "Attachment": "att"}
PROVISION_WORD = {"section": "sec", "regulation": "reg", "article": "art", "rule": "rule", "paragraph": "para",
                  "schedule": "para", "order": "art"}
# kinds that carry a printed designation (others are counted)
LABELLED = {"division", "provision", "paragraph", "subparagraph", "point", "indent", "annex"}
SINGLE = {"pre", "sig", "enact", "hd"}   # steps that stand alone when only one sibling has them
