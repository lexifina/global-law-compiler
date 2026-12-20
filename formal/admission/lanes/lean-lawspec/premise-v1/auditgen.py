import re,pathlib
print('import Inspect\nimport Diagnostics')
for t,neg,n,k in re.findall(r'^theorem (\w+) : (¬?)\(trial% (\S+) (\w+)\)',pathlib.Path('Diagnostics.lean').read_text(),re.M):
 print('#inspectTrial Diagnostics.'+t,n,k,'refutation' if neg else ('witness' if k=='allInputs' else 'deletion'))
