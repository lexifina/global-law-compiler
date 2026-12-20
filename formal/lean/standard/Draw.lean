import Rounds
open Runoff Poll Rank
def b0 : Box := [(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(bac,abc),(bac,abc),(bac,abc),(bca,bca),(bca,bca),(bca,bca),(bca,bca),(bca,bca),(cab,cab),(cab,cab),(cab,cab),(cab,cab),(cba,cba),(cba,cba)]
example : count b0 = true := by decide
example : 21 ≤ b0.length := least b0 (by decide)
def b1 : Box := [(bca,bac),(bca,bac)]
example : count b1 = false := by decide
def b2 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b2 = true := by decide
example : 21 ≤ b2.length := least b2 (by decide)
def b3 : Box := [(abc,abc),(bac,abc),(bac,bac),(bac,bac),(bac,bac),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b3 = false := by decide
def b4 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b4 = true := by decide
example : 21 ≤ b4.length := least b4 (by decide)
def b5 : Box := [(cba,acb),(cba,acb)]
example : count b5 = false := by decide
def b6 : Box := [(bca,bac),(cba,acb),(cba,acb),(cba,cba)]
example : count b6 = false := by decide
def b7 : Box := [(abc,abc),(bac,bac),(bac,bac)]
example : count b7 = false := by decide
def b8 : Box := [(acb,acb),(acb,acb)]
example : count b8 = false := by decide
def b9 : Box := [(abc,abc),(abc,abc),(abc,abc),(bca,abc),(cab,cab),(cba,acb)]
example : count b9 = false := by decide
def b10 : Box := [(cab,cab),(cab,cab)]
example : count b10 = false := by decide
def b11 : Box := [(bca,bca),(bca,bca),(cba,acb),(cba,acb),(cba,acb),(cba,cba),(cba,cba)]
example : count b11 = false := by decide
def b12 : Box := [(bca,bac),(cab,acb)]
example : count b12 = false := by decide
def b13 : Box := [(bac,bac),(cba,cab),(cba,cab)]
example : count b13 = false := by decide
def b14 : Box := [(bca,bac),(cab,acb)]
example : count b14 = false := by decide
def b15 : Box := [(bac,bac),(cba,acb),(cba,acb)]
example : count b15 = false := by decide
def b16 : Box := [(abc,abc),(abc,abc),(bca,bca)]
example : count b16 = false := by decide
def b17 : Box := [(cab,acb),(cab,cab)]
example : count b17 = false := by decide
def b18 : Box := [(bca,bca),(bca,bca),(bca,bca),(cba,acb),(cba,acb),(cba,acb),(cba,acb),(cba,cba),(cba,cba)]
example : count b18 = false := by decide
def b19 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,abc),(bac,bac),(bac,bac),(cab,cab),(cab,cab),(cab,cab),(cba,cba),(cba,cba),(cba,cba)]
example : count b19 = false := by decide
def b20 : Box := [(acb,acb),(acb,acb),(acb,acb),(acb,acb),(bac,bac),(bca,bca),(cba,cba),(cba,cba),(cba,cba)]
example : count b20 = false := by decide
def b21 : Box := [(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cba,acb),(cba,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b21 = false := by decide
def b22 : Box := [(acb,acb),(acb,acb),(acb,acb),(acb,acb),(bca,abc),(bca,bac),(bca,bca),(cba,cab),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b22 = false := by decide
def b23 : Box := [(acb,acb),(acb,acb),(acb,acb),(acb,acb),(bac,abc),(bac,bac),(bac,bac),(cab,cab),(cab,cab),(cab,cab),(cba,cab),(cba,cab),(cba,cab)]
example : count b23 = false := by decide
def b24 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b24 = true := by decide
example : 21 ≤ b24.length := least b24 (by decide)
def b25 : Box := [(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(cab,cab),(cab,cab),(cab,cab),(cab,cab),(cab,cab),(cab,cab),(bac,abc),(bac,abc),(bca,bca),(bca,bca),(bca,bca),(bca,bca),(bca,bca)]
example : count b25 = true := by decide
example : 21 ≤ b25.length := least b25 (by decide)
def b26 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b26 = true := by decide
example : 21 ≤ b26.length := least b26 (by decide)
def b27 : Box := [(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(cab,cab),(cab,cab),(cab,cab),(cab,cab),(cab,cab),(cab,cab),(bac,abc),(bac,abc),(bca,bca),(bca,bca),(bca,bca),(bca,bca),(bca,bca)]
example : count b27 = true := by decide
example : 21 ≤ b27.length := least b27 (by decide)
def b28 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b28 = true := by decide
example : 21 ≤ b28.length := least b28 (by decide)
def b29 : Box := [(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(cab,cab),(cab,cab),(cab,cab),(cab,cab),(cab,cab),(cab,cab),(bac,abc),(bac,abc),(bac,abc),(bca,bca),(bca,bca),(bca,bca),(bca,bca),(bca,bca)]
example : count b29 = true := by decide
example : 21 ≤ b29.length := least b29 (by decide)
def b30 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b30 = true := by decide
example : 21 ≤ b30.length := least b30 (by decide)
def b31 : Box := [(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(cab,cab),(cab,cab),(cab,cab),(cab,cab),(cab,cab),(cab,cab),(bac,abc),(bac,abc),(bca,bca),(bca,bca),(bca,bca),(bca,bca),(bca,bca)]
example : count b31 = true := by decide
example : 21 ≤ b31.length := least b31 (by decide)
def b32 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b32 = true := by decide
example : 21 ≤ b32.length := least b32 (by decide)
def b33 : Box := [(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(cab,cab),(cab,cab),(cab,cab),(cab,cab),(cba,cba),(cba,cba),(bac,abc),(bac,abc),(bac,abc),(bca,bca),(bca,bca),(bca,bca),(bca,bca),(bca,bca)]
example : count b33 = true := by decide
example : 21 ≤ b33.length := least b33 (by decide)
def b34 : Box := [(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(acb,acb),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b34 = false := by decide
def b35 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(cab,cab),(cab,cab),(cab,cab),(cab,cab),(cab,cab),(bac,abc),(bac,abc),(bca,bca),(bca,bca),(bca,bca),(bca,bca)]
example : count b35 = false := by decide
def b36 : Box := []
example : count b36 = false := by decide
def b37 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(abc,abc)]
example : count b37 = false := by decide
def b38 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(abc,acb)]
example : count b38 = false := by decide
def b39 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(abc,bac)]
example : count b39 = false := by decide
def b40 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(abc,bca)]
example : count b40 = false := by decide
def b41 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(abc,cab)]
example : count b41 = false := by decide
def b42 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(abc,cba)]
example : count b42 = false := by decide
def b43 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(acb,abc)]
example : count b43 = false := by decide
def b44 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(acb,acb)]
example : count b44 = false := by decide
def b45 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(acb,bac)]
example : count b45 = false := by decide
def b46 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(acb,bca)]
example : count b46 = false := by decide
def b47 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(acb,cab)]
example : count b47 = false := by decide
def b48 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(acb,cba)]
example : count b48 = false := by decide
def b49 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(bac,abc)]
example : count b49 = false := by decide
def b50 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(bac,acb)]
example : count b50 = false := by decide
def b51 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(bac,bac)]
example : count b51 = false := by decide
def b52 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(bac,bca)]
example : count b52 = false := by decide
def b53 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(bac,cab)]
example : count b53 = false := by decide
def b54 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(bac,cba)]
example : count b54 = false := by decide
def b55 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(bca,abc)]
example : count b55 = false := by decide
def b56 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(bca,acb)]
example : count b56 = false := by decide
def b57 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(bca,bac)]
example : count b57 = false := by decide
def b58 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(bca,bca)]
example : count b58 = false := by decide
def b59 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(bca,cab)]
example : count b59 = false := by decide
def b60 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(bca,cba)]
example : count b60 = false := by decide
def b61 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cab,abc)]
example : count b61 = false := by decide
def b62 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cab,acb)]
example : count b62 = false := by decide
def b63 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cab,bac)]
example : count b63 = false := by decide
def b64 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cab,bca)]
example : count b64 = false := by decide
def b65 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cab,cab)]
example : count b65 = false := by decide
def b66 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cab,cba)]
example : count b66 = false := by decide
def b67 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,abc)]
example : count b67 = false := by decide
def b68 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,acb)]
example : count b68 = false := by decide
def b69 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,bac)]
example : count b69 = false := by decide
def b70 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,bca)]
example : count b70 = false := by decide
def b71 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cab)]
example : count b71 = false := by decide
def b72 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b72 = false := by decide
def b73 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b73 = false := by decide
def b74 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b74 = false := by decide
def b75 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b75 = false := by decide
def b76 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b76 = false := by decide
def b77 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b77 = false := by decide
def b78 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b78 = false := by decide
def b79 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b79 = false := by decide
def b80 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b80 = false := by decide
def b81 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b81 = false := by decide
def b82 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b82 = false := by decide
def b83 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b83 = false := by decide
def b84 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b84 = false := by decide
def b85 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b85 = false := by decide
def b86 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b86 = false := by decide
def b87 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b87 = false := by decide
def b88 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b88 = false := by decide
def b89 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b89 = false := by decide
def b90 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b90 = false := by decide
def b91 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b91 = false := by decide
def b92 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b92 = false := by decide
def b93 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b93 = false := by decide
def b94 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b94 = true := by decide
example : 21 ≤ b94.length := least b94 (by decide)
def b95 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b95 = true := by decide
example : 21 ≤ b95.length := least b95 (by decide)
def b96 : Box := [(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(abc,abc),(bac,bac),(bac,bac),(bac,bac),(bac,bac),(bca,bca),(bca,bca),(cab,acb),(cab,acb),(cab,acb),(cba,cba),(cba,cba),(cba,cba),(cba,cba),(cba,cba)]
example : count b96 = true := by decide
example : 21 ≤ b96.length := least b96 (by decide)
def main : IO Unit := do
  IO.println (inspect b0)
  IO.println (inspect b1)
  IO.println (inspect b2)
  IO.println (inspect b3)
  IO.println (inspect b4)
  IO.println (inspect b5)
  IO.println (inspect b6)
  IO.println (inspect b7)
  IO.println (inspect b8)
  IO.println (inspect b9)
  IO.println (inspect b10)
  IO.println (inspect b11)
  IO.println (inspect b12)
  IO.println (inspect b13)
  IO.println (inspect b14)
  IO.println (inspect b15)
  IO.println (inspect b16)
  IO.println (inspect b17)
  IO.println (inspect b18)
  IO.println (inspect b19)
  IO.println (inspect b20)
  IO.println (inspect b21)
  IO.println (inspect b22)
  IO.println (inspect b23)
  IO.println (inspect b24)
  IO.println (inspect b25)
  IO.println (inspect b26)
  IO.println (inspect b27)
  IO.println (inspect b28)
  IO.println (inspect b29)
  IO.println (inspect b30)
  IO.println (inspect b31)
  IO.println (inspect b32)
  IO.println (inspect b33)
  IO.println (inspect b34)
  IO.println (inspect b35)
  IO.println (inspect b36)
  IO.println (inspect b37)
  IO.println (inspect b38)
  IO.println (inspect b39)
  IO.println (inspect b40)
  IO.println (inspect b41)
  IO.println (inspect b42)
  IO.println (inspect b43)
  IO.println (inspect b44)
  IO.println (inspect b45)
  IO.println (inspect b46)
  IO.println (inspect b47)
  IO.println (inspect b48)
  IO.println (inspect b49)
  IO.println (inspect b50)
  IO.println (inspect b51)
  IO.println (inspect b52)
  IO.println (inspect b53)
  IO.println (inspect b54)
  IO.println (inspect b55)
  IO.println (inspect b56)
  IO.println (inspect b57)
  IO.println (inspect b58)
  IO.println (inspect b59)
  IO.println (inspect b60)
  IO.println (inspect b61)
  IO.println (inspect b62)
  IO.println (inspect b63)
  IO.println (inspect b64)
  IO.println (inspect b65)
  IO.println (inspect b66)
  IO.println (inspect b67)
  IO.println (inspect b68)
  IO.println (inspect b69)
  IO.println (inspect b70)
  IO.println (inspect b71)
  IO.println (inspect b72)
  IO.println (inspect b73)
  IO.println (inspect b74)
  IO.println (inspect b75)
  IO.println (inspect b76)
  IO.println (inspect b77)
  IO.println (inspect b78)
  IO.println (inspect b79)
  IO.println (inspect b80)
  IO.println (inspect b81)
  IO.println (inspect b82)
  IO.println (inspect b83)
  IO.println (inspect b84)
  IO.println (inspect b85)
  IO.println (inspect b86)
  IO.println (inspect b87)
  IO.println (inspect b88)
  IO.println (inspect b89)
  IO.println (inspect b90)
  IO.println (inspect b91)
  IO.println (inspect b92)
  IO.println (inspect b93)
  IO.println (inspect b94)
  IO.println (inspect b95)
  IO.println (inspect b96)
