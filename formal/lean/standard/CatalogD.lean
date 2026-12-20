import LexD
open RuleSpan RuleSpan.Lex
namespace CatalogD
def shelf : Book := [⟨"bezwzględna większość".toList,⟨1,2,.strict⟩⟩,⟨"bezwzględnej większości".toList,⟨1,2,.strict⟩⟩,⟨"bezwzględną większością".toList,⟨1,2,.strict⟩⟩,⟨"bezwzględną większość".toList,⟨1,2,.strict⟩⟩,⟨"meer dan de helft".toList,⟨1,2,.strict⟩⟩,⟨"volstrekte meerderheid".toList,⟨1,2,.strict⟩⟩,⟨"三分の二以上".toList,⟨2,3,.inclusive⟩⟩,⟨"過半数".toList,⟨1,2,.strict⟩⟩]
set_option maxHeartbeats 700000 in
theorem clear : safe shelf = true := by decide
end CatalogD
