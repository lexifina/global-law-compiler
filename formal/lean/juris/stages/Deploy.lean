import stages.Choice
open Choice
example : scan [0] (-5, 5) [⟨[0],(5,8)⟩, ⟨[0],(-8,-7)⟩, ⟨[0],(4,8)⟩, ⟨[0],(-8,5)⟩, ⟨[0],(5,9)⟩, ⟨[0],(-6,8)⟩] (fun v => match v with | a :: b :: _ :: _ => a != b | _ => false) = true := by decide
example : scan [0] (-5, 5) [⟨[0],(5,8)⟩, ⟨[0],(-8,-7)⟩, ⟨[0],(4,8)⟩, ⟨[0],(-8,5)⟩, ⟨[0],(5,9)⟩, ⟨[0],(-6,8)⟩] (fun v => match v with | a :: b :: c :: _ => (!a || c) != (!b || c) | _ => false) = false := by decide
example : scan [0] (-5, 5) [⟨[0],(5,8)⟩, ⟨[0],(-8,-7)⟩, ⟨[0],(4,8)⟩, ⟨[0],(-8,5)⟩, ⟨[0],(5,9)⟩, ⟨[0],(-6,8)⟩] (fun v => match v with | a :: _ :: _ :: _ => !a | _ => false) = true := by decide
example : scan [0] (-5, 5) [⟨[0],(5,8)⟩, ⟨[0],(-8,-7)⟩, ⟨[0],(4,8)⟩, ⟨[0],(-8,5)⟩, ⟨[0],(5,9)⟩, ⟨[0],(-6,8)⟩] (fun v => match v with | a :: _ :: c :: _ => !(c || !a) | _ => false) = false := by decide
example : scan [0, 1, 2, 3] (-5, 5) [⟨[0, 3, 2, 1],(-5,4)⟩, ⟨[3, 0],(-3,-3)⟩, ⟨[0],(4,7)⟩, ⟨[2, 3],(6,8)⟩] (fun v => match v with | a :: b :: _ :: _ => a != b | _ => false) = true := by decide
example : scan [0, 1, 2, 3] (-5, 5) [⟨[0, 3, 2, 1],(-5,4)⟩, ⟨[3, 0],(-3,-3)⟩, ⟨[0],(4,7)⟩, ⟨[2, 3],(6,8)⟩] (fun v => match v with | a :: b :: c :: _ => (!a || c) != (!b || c) | _ => false) = true := by decide
example : scan [0, 1, 2, 3] (-5, 5) [⟨[0, 3, 2, 1],(-5,4)⟩, ⟨[3, 0],(-3,-3)⟩, ⟨[0],(4,7)⟩, ⟨[2, 3],(6,8)⟩] (fun v => match v with | a :: _ :: _ :: _ => !a | _ => false) = true := by decide
example : scan [0, 1, 2, 3] (-5, 5) [⟨[0, 3, 2, 1],(-5,4)⟩, ⟨[3, 0],(-3,-3)⟩, ⟨[0],(4,7)⟩, ⟨[2, 3],(6,8)⟩] (fun v => match v with | a :: _ :: c :: _ => !(c || !a) | _ => false) = true := by decide
example : scan [0, 1] (-5, 5) [⟨[0, 1],(-2,5)⟩, ⟨[1],(5,8)⟩, ⟨[1, 0],(6,6)⟩] (fun v => match v with | a :: b :: _ :: _ => a != b | _ => false) = true := by decide
example : scan [0, 1] (-5, 5) [⟨[0, 1],(-2,5)⟩, ⟨[1],(5,8)⟩, ⟨[1, 0],(6,6)⟩] (fun v => match v with | a :: b :: c :: _ => (!a || c) != (!b || c) | _ => false) = true := by decide
example : scan [0, 1] (-5, 5) [⟨[0, 1],(-2,5)⟩, ⟨[1],(5,8)⟩, ⟨[1, 0],(6,6)⟩] (fun v => match v with | a :: _ :: _ :: _ => !a | _ => false) = true := by decide
example : scan [0, 1] (-5, 5) [⟨[0, 1],(-2,5)⟩, ⟨[1],(5,8)⟩, ⟨[1, 0],(6,6)⟩] (fun v => match v with | a :: _ :: c :: _ => !(c || !a) | _ => false) = true := by decide
example : scan [0] (-5, 5) [⟨[0],(3,4)⟩, ⟨[0],(-6,5)⟩, ⟨[0],(6,8)⟩, ⟨[0],(-6,-1)⟩, ⟨[0],(-5,9)⟩, ⟨[0],(-7,1)⟩] (fun v => match v with | a :: b :: _ :: _ => a != b | _ => false) = true := by decide
example : scan [0] (-5, 5) [⟨[0],(3,4)⟩, ⟨[0],(-6,5)⟩, ⟨[0],(6,8)⟩, ⟨[0],(-6,-1)⟩, ⟨[0],(-5,9)⟩, ⟨[0],(-7,1)⟩] (fun v => match v with | a :: b :: c :: _ => (!a || c) != (!b || c) | _ => false) = true := by decide
example : scan [0] (-5, 5) [⟨[0],(3,4)⟩, ⟨[0],(-6,5)⟩, ⟨[0],(6,8)⟩, ⟨[0],(-6,-1)⟩, ⟨[0],(-5,9)⟩, ⟨[0],(-7,1)⟩] (fun v => match v with | a :: _ :: _ :: _ => !a | _ => false) = true := by decide
example : scan [0] (-5, 5) [⟨[0],(3,4)⟩, ⟨[0],(-6,5)⟩, ⟨[0],(6,8)⟩, ⟨[0],(-6,-1)⟩, ⟨[0],(-5,9)⟩, ⟨[0],(-7,1)⟩] (fun v => match v with | a :: _ :: c :: _ => !(c || !a) | _ => false) = true := by decide
example : scan [0, 1] (-5, 5) [⟨[1, 0],(-7,-7)⟩, ⟨[0],(-7,-2)⟩, ⟨[0, 1],(1,4)⟩, ⟨[1, 0],(1,2)⟩] (fun v => match v with | a :: b :: _ :: _ => a != b | _ => false) = true := by decide
example : scan [0, 1] (-5, 5) [⟨[1, 0],(-7,-7)⟩, ⟨[0],(-7,-2)⟩, ⟨[0, 1],(1,4)⟩, ⟨[1, 0],(1,2)⟩] (fun v => match v with | a :: b :: c :: _ => (!a || c) != (!b || c) | _ => false) = true := by decide
example : scan [0, 1] (-5, 5) [⟨[1, 0],(-7,-7)⟩, ⟨[0],(-7,-2)⟩, ⟨[0, 1],(1,4)⟩, ⟨[1, 0],(1,2)⟩] (fun v => match v with | a :: _ :: _ :: _ => !a | _ => false) = true := by decide
example : scan [0, 1] (-5, 5) [⟨[1, 0],(-7,-7)⟩, ⟨[0],(-7,-2)⟩, ⟨[0, 1],(1,4)⟩, ⟨[1, 0],(1,2)⟩] (fun v => match v with | a :: _ :: c :: _ => !(c || !a) | _ => false) = false := by decide
example : scan [0, 1, 2, 3] (-5, 5) [⟨[3, 0],(-5,9)⟩, ⟨[1, 2, 3, 0],(-7,1)⟩, ⟨[1, 2, 0],(3,6)⟩, ⟨[1, 3],(2,9)⟩] (fun v => match v with | a :: b :: _ :: _ => a != b | _ => false) = true := by decide
example : scan [0, 1, 2, 3] (-5, 5) [⟨[3, 0],(-5,9)⟩, ⟨[1, 2, 3, 0],(-7,1)⟩, ⟨[1, 2, 0],(3,6)⟩, ⟨[1, 3],(2,9)⟩] (fun v => match v with | a :: b :: c :: _ => (!a || c) != (!b || c) | _ => false) = true := by decide
example : scan [0, 1, 2, 3] (-5, 5) [⟨[3, 0],(-5,9)⟩, ⟨[1, 2, 3, 0],(-7,1)⟩, ⟨[1, 2, 0],(3,6)⟩, ⟨[1, 3],(2,9)⟩] (fun v => match v with | a :: _ :: _ :: _ => !a | _ => false) = true := by decide
example : scan [0, 1, 2, 3] (-5, 5) [⟨[3, 0],(-5,9)⟩, ⟨[1, 2, 3, 0],(-7,1)⟩, ⟨[1, 2, 0],(3,6)⟩, ⟨[1, 3],(2,9)⟩] (fun v => match v with | a :: _ :: c :: _ => !(c || !a) | _ => false) = true := by decide
example : scan [0, 1, 2, 3] (-5, 5) [⟨[3, 2, 1],(-8,3)⟩, ⟨[3, 2, 0],(0,4)⟩, ⟨[2, 0],(-6,7)⟩] (fun v => match v with | a :: b :: _ :: _ => a != b | _ => false) = true := by decide
example : scan [0, 1, 2, 3] (-5, 5) [⟨[3, 2, 1],(-8,3)⟩, ⟨[3, 2, 0],(0,4)⟩, ⟨[2, 0],(-6,7)⟩] (fun v => match v with | a :: b :: c :: _ => (!a || c) != (!b || c) | _ => false) = true := by decide
example : scan [0, 1, 2, 3] (-5, 5) [⟨[3, 2, 1],(-8,3)⟩, ⟨[3, 2, 0],(0,4)⟩, ⟨[2, 0],(-6,7)⟩] (fun v => match v with | a :: _ :: _ :: _ => !a | _ => false) = true := by decide
example : scan [0, 1, 2, 3] (-5, 5) [⟨[3, 2, 1],(-8,3)⟩, ⟨[3, 2, 0],(0,4)⟩, ⟨[2, 0],(-6,7)⟩] (fun v => match v with | a :: _ :: c :: _ => !(c || !a) | _ => false) = true := by decide
example : scan [0, 1, 2, 3, 4] (-5, 5) [⟨[3, 4],(-3,1)⟩, ⟨[3, 1, 0],(5,9)⟩, ⟨[3],(-7,-5)⟩, ⟨[0, 4, 3],(-3,-1)⟩, ⟨[2, 3],(5,7)⟩, ⟨[3, 1, 2, 4],(3,4)⟩] (fun v => match v with | a :: b :: _ :: _ => a != b | _ => false) = true := by decide
example : scan [0, 1, 2, 3, 4] (-5, 5) [⟨[3, 4],(-3,1)⟩, ⟨[3, 1, 0],(5,9)⟩, ⟨[3],(-7,-5)⟩, ⟨[0, 4, 3],(-3,-1)⟩, ⟨[2, 3],(5,7)⟩, ⟨[3, 1, 2, 4],(3,4)⟩] (fun v => match v with | a :: b :: c :: _ => (!a || c) != (!b || c) | _ => false) = true := by decide
example : scan [0, 1, 2, 3, 4] (-5, 5) [⟨[3, 4],(-3,1)⟩, ⟨[3, 1, 0],(5,9)⟩, ⟨[3],(-7,-5)⟩, ⟨[0, 4, 3],(-3,-1)⟩, ⟨[2, 3],(5,7)⟩, ⟨[3, 1, 2, 4],(3,4)⟩] (fun v => match v with | a :: _ :: _ :: _ => !a | _ => false) = true := by decide
example : scan [0, 1, 2, 3, 4] (-5, 5) [⟨[3, 4],(-3,1)⟩, ⟨[3, 1, 0],(5,9)⟩, ⟨[3],(-7,-5)⟩, ⟨[0, 4, 3],(-3,-1)⟩, ⟨[2, 3],(5,7)⟩, ⟨[3, 1, 2, 4],(3,4)⟩] (fun v => match v with | a :: _ :: c :: _ => !(c || !a) | _ => false) = true := by decide
example : scan [0, 1] (-5, 5) [⟨[0, 1],(4,4)⟩, ⟨[1],(-8,2)⟩, ⟨[0],(5,6)⟩, ⟨[1],(3,5)⟩, ⟨[0, 1],(-2,2)⟩, ⟨[1, 0],(-4,3)⟩] (fun v => match v with | a :: b :: _ :: _ => a != b | _ => false) = true := by decide
example : scan [0, 1] (-5, 5) [⟨[0, 1],(4,4)⟩, ⟨[1],(-8,2)⟩, ⟨[0],(5,6)⟩, ⟨[1],(3,5)⟩, ⟨[0, 1],(-2,2)⟩, ⟨[1, 0],(-4,3)⟩] (fun v => match v with | a :: b :: c :: _ => (!a || c) != (!b || c) | _ => false) = true := by decide
example : scan [0, 1] (-5, 5) [⟨[0, 1],(4,4)⟩, ⟨[1],(-8,2)⟩, ⟨[0],(5,6)⟩, ⟨[1],(3,5)⟩, ⟨[0, 1],(-2,2)⟩, ⟨[1, 0],(-4,3)⟩] (fun v => match v with | a :: _ :: _ :: _ => !a | _ => false) = true := by decide
example : scan [0, 1] (-5, 5) [⟨[0, 1],(4,4)⟩, ⟨[1],(-8,2)⟩, ⟨[0],(5,6)⟩, ⟨[1],(3,5)⟩, ⟨[0, 1],(-2,2)⟩, ⟨[1, 0],(-4,3)⟩] (fun v => match v with | a :: _ :: c :: _ => !(c || !a) | _ => false) = true := by decide
example : scan [0] (-5, 5) [⟨[0],(-6,-1)⟩, ⟨[0],(6,7)⟩, ⟨[0],(-3,3)⟩] (fun v => match v with | a :: b :: _ :: _ => a != b | _ => false) = true := by decide
example : scan [0] (-5, 5) [⟨[0],(-6,-1)⟩, ⟨[0],(6,7)⟩, ⟨[0],(-3,3)⟩] (fun v => match v with | a :: b :: c :: _ => (!a || c) != (!b || c) | _ => false) = true := by decide
example : scan [0] (-5, 5) [⟨[0],(-6,-1)⟩, ⟨[0],(6,7)⟩, ⟨[0],(-3,3)⟩] (fun v => match v with | a :: _ :: _ :: _ => !a | _ => false) = true := by decide
example : scan [0] (-5, 5) [⟨[0],(-6,-1)⟩, ⟨[0],(6,7)⟩, ⟨[0],(-3,3)⟩] (fun v => match v with | a :: _ :: c :: _ => !(c || !a) | _ => false) = true := by decide
