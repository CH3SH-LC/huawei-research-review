# 2026.acl-long.808 | PDF pp. 34
# https://aclanthology.org/2026.acl-long.808.pdf
if not __debug__: raise RuntimeError("Run without -O")
for overall,rows in [(.925,[.998,.982,.982,.965,.993,.994,.986,.978]),(.860,[.979,.926,.886,.955,.985,.981,.992,.986])]:
    print(overall,min(rows),sum(rows)/len(rows))
    assert min(rows)-overall>.001
