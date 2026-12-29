# 2026.emnlp-main.100 | PDF pp. 19
# https://aclanthology.org/2026.emnlp-main.100.pdf
if not __debug__: raise RuntimeError("Run without -O")
for row in [[30.9,26.95],[33.73,25.25,26.04]]:
    print(max(row),38.77-max(row))
    assert max(row)+.05<35.39-.005
