"""Reuse exactly the existing direct check and no surrounding I/O from register/credit.py."""
import ast
from pathlib import Path

def direct():
 tree=ast.parse(Path('../../../register/credit.py').read_text())
 expr,=[node.value for node in tree.body if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name)and t.id=='op' for t in node.targets)]
 lam,=[v for k,v in zip(expr.keys,expr.values,strict=True) if isinstance(k,ast.Constant)and k.value=='unique']
 # Restrict to the entire exact AST of a two-name comparison before running any code.
 assert __debug__ and ast.dump(lam)==ast.dump(ast.parse('lambda a,b: a==b',mode='eval').body)
 return eval(compile(ast.Expression(lam),'op[unique]','eval'),{'__builtins__':{}})
