# treecheck

Three checks on parsed laws and court decisions (the compiler's syntax trees). Python 3 (tested with 3.12 and 3.14), standard library only.

| Check | Finds | Misses |
|---|---|---|
| `numbering` | a number skipped or printed twice in an otherwise regular list (articles 1, 2, 4; points a, b, b) and, for a skipped one, whether the text prints it after all (then the tree is wrong, not the law) | lists of two, the first and last numbers of a list, skips of more than three, lists with inserted numbers (5a), number words and numerals of other scripts |
| `unread` | three or more consecutive numbers at line starts that the tree does not hold as numbered parts | numbers inside a line; numbers without `.`, `)` or a dash |
| `refs` | marked cross-references whose target is not there: a link inside the act, or "section 12 of the X Act" where the X Act is among the trees given | references without markup in the source; provisions with a letter (12A); two of "sections 4 and 5" |

Input: legislation.gov.uk XML, a bundle folder (`tables/`, `blobs/`) as the front ends write it, a saved tree (`.json`), or a
folder of these. Output: one tab-separated line per hit, counts on standard error. Exit status: 0 no hit, 1 hits, 2 nothing to check.

## Run it

From the top of the repository, on the decision trees kept as test data and on two invented acts in [sample](sample) (tabs shown as spaces):

```sh
python3 compiler/tools/treecheck/treecheck.py numbering compiler/tests/classes/fixtures/trees
python3 compiler/tools/treecheck/treecheck.py unread compiler/tests/classes/fixtures/trees/tr-re34-16.json.gz
python3 compiler/tools/treecheck/treecheck.py refs --all compiler/tools/treecheck/sample
```

```text
hr-pack17.json.gz   twice    IV. after IV.   IV. Žalbe državnog odvjetnika i optuženog Ž. M. u ostalom dijelu se odbijaju kao neosnovan
tr-pack13.json.gz   twice    3. after 3.     3. Bozulan kısım yönünden yeniden bir karar verilmek üzere dosyanın anılan Daireye gönderi
tr-r476-12.json.gz  twice    4. after 4.     4. Dosyanın anılan Mahkemeye gönderilmesine,
tr-re34-16.json.gz  skipped  4- after 2- (the text prints it, the tree lacks it)   4- Kodlama Verisinin Hukuki Niteliği
117 trees, 1 skipped, 3 twice

tr-re34-16.json.gz  unread   3- of 1- 2- 3- 4- 5- 6-   3- Kodlama Sistematiğinin İşleyine Dair Diğer Beyanlar
1 trees, 1 unread

act.xml    resolved  w:gb/ukpga/2999/1                 a lighthouse. 3 A keeper who breaks section 1
order.xml  resolved  w:gb/ukpga/2999/1                 is made under section 2 of the Invented Lighthouses Act 2999
order.xml  missing   article-9                         Lighthouses Act 2999. 2 Lighthouses listed under article 9
order.xml  missing   section 12 of w:gb/ukpga/2999/1   are exempt. 4 Section 12 of the Invented Lighthouses Act 2999
order.xml  not held  http://www.legislation.gov.uk/id/ukpga/2998/4   5 Nor does section 3 of the Invented Harbours Act 2998
2 trees, 2 missing, 1 not held, 2 resolved
```

On real law, put the acts that cite and the acts they cite in one folder:

```sh
mkdir law && for i in uksi/2007/2088 uksi/2002/2104; do
  curl -sSL "https://www.legislation.gov.uk/$i/made/data.xml" -o "law/$(echo $i | tr / -).xml"; done
python3 compiler/tools/treecheck/treecheck.py refs law
```

This reports that S.I. 2007/2088 cites regulations 12 and 13 of S.I. 2002/2104, which has four regulations.

## A hit is a lead, not a confirmed error

Read the official text before calling anything a mistake. Results on 20 December 2026:

| Check | Run on | Hits | Checked | Right |
|---|---|---|---|---|
| `numbering` | the 117 decision trees here | 4 | 4 | 4: three numbers printed twice in the decision, one missed by the parser |
| `numbering` | 8,000 UK instruments as made | 74 | 30 | 25 numbers really skipped or repeated in the published text; 4 stray numbers in the publisher's markup; 1 false (guarded since) |
| `unread` | the 117 decision trees here | 10 | 10 | 10 are numbered lines without a numbered part; 7 of them are lists quoted from a statute |
| `refs` | 48,000 UK instruments as made | 28 (19 different targets) among 2,688 checked | the 19 | 14 cite a provision the instrument never had, 2 are wrong links of the publisher, 2 false (a later insertion, a misread phrase), 1 undecided |

Known false alarms: a number left out on purpose or lost by the publisher's transcription; acts reprinted in part; consolidated
texts that print a future version beside the current one; a citing act newer than the version of the cited act you supply. Give
`refs` versions of the same date. On UK XML most `unread` hits are rows of tables and short lists that the publisher does not mark.

To compare a tree with a separate listing of the same act, see
[trees.md](../../../docs/reproduce/trees.md#check-numbering-in-a-real-tree-against-the-source-listing).
Tests: `python3 -m pytest compiler/tests/treecheck`.
