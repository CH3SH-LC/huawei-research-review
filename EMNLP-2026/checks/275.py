# 2026.emnlp-main.2400 | PDF pp. 8/11/15
# https://aclanthology.org/2026.emnlp-main.2400.pdf
if not __debug__: raise RuntimeError("Run without -O")
for o,s,h in [(32.7,33.6,33),(31.8,33.3,32.4),(20.7,22.1,21.1),(19.4,21.8,20.1)]:
    print(o,min(s,h)-o)
    assert min(s,h)-o>.1
