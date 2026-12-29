# 2026.acl-long.281 | PDF pp. 5
# https://aclanthology.org/2026.acl-long.281.pdf
if not __debug__: raise RuntimeError("Run without -O")
sequence=["o0","a0","o1","a1"]
history=sequence[:2]
latest=sequence[sequence.index("a1")-1]
print(history,latest)
assert "o0" in history and latest!="o0"
