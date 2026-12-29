# 2026.findings-emnlp.2228 | PDF pp. 3/5/6
# https://aclanthology.org/2026.findings-emnlp.2228.pdf
if not __debug__: raise RuntimeError("Run without -O")
def step(c):
    masked,pending=True,False
    if c>=.9:masked=False
    elif c>=.8:masked,pending=False,True
    return masked,pending
print(step(.85),step(.7))
assert step(.85)==(False,True) and step(.7)==(True,False)
