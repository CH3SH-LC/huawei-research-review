"""Table 1 on page 9 of arXiv:2605.15684v1. Arithmetic only, no downloads."""
import hashlib
import sys
from pathlib import Path

if len(sys.argv)>1:
    h=hashlib.sha256()
    with Path(sys.argv[1]).open("rb") as f:
        for chunk in iter(lambda:f.read(262144), b''):
            h.update(chunk)
    assert h.hexdigest()=="67a0bb9b0c5579e2a5dcd92bb82bcaa4e53984955fd271b8a54fab2173c70175"
    print("SHA-256 OK")

# Table 1. Scores in hundredths. Photo, Animation, Concept, Paint, Average.
rows=[
    [3053,3290,3158,3158,3165],  # PixArt
    [2876,3190,3066,3051,3046],  # SD-XL
    [2911,3339,3240,3211,3157],  # SD-3.5-medium
    [3122,3392,3235,3283,3258],  # FLUX.1-dev
]
a,b=rows[0],rows[2]
assert b[-1]<a[-1]
assert sum(b[:4])-4*b[-1]>4
assert sum(b[:4])-sum(a[:4])==42
print("SD-3.5-medium / PixArt equal means",sum(b[:4])/400,sum(a[:4])/400)
c=[118,-151,54,-14]
contrasts=[sum(w*(r[j]-r[-1]) for w,r in zip(c,rows)) for j in range(4)]
assert contrasts==[1074,958,958,985]
limit=sum(map(abs,c))
assert min(contrasts)>limit
print("Column contrasts",contrasts,"limit",limit)
