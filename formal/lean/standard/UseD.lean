import PaintD
import CrossingD
import CatalogD
namespace CatalogD
open RuleSpan RuleSpan.Lex

def doc (ps : List Piece) := (printText ps).toList

theorem cleanDoc (s : Text) : clean shelf s = true := (lex04 shelf).mp clear s

theorem repaint (s : Text) : aligned shelf (paint shelf s) := (lex06 shelf s (cleanDoc s)).2

theorem recover (s : Text) : ((findAll shelf s).map (Fact.hit s)).Perm (emit origin (paint shelf s)) := by
  have t := lex07 shelf _ (repaint s)
  rwa [(lex06 shelf s (cleanDoc s)).1,String.toList_ofList] at t

theorem update (l old new r : Text) :
    Exact (patch shelf l old new r (findAll shelf (l ++ old ++ r))) shelf (l ++ new ++ r) :=
  lex02 shelf l old new r _ (lex01 shelf _).1

end CatalogD
