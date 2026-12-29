# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'HiePlace.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='09c69ab282df6fca087a76026a19ab330fdf21d87593152cde4af133ba2588bc'
print('HiePlace PDF verified')
manual=[3635,5051,24969,21426,45829,17179,47327,41661,39066,50111,266521,181387,336814,214675,159582]
base=[1546,3323,25029,11271,24123,12763,20453,18326,19515,6495]
ours=[1413,3718,24939,9450,24044,12323,19843,18144,15961,18723,73462,62540,83018,45445,81978]
assert sum(ours[:10])==148558 and sum(base)==142844
assert sum(a<b for a,b in zip(ours,base))==8
a=sum(ours[:10])/sum(base)-1
b=sum(x/y-1 for x,y in zip(ours,base))/10
c=1-sum(ours)/sum(manual)
print('change vs [25]: total, mean of rates, reduction vs manual',a,b,c)
assert [round(v*100,2) for v in (a,b)]==[4,14.91] and round(c*100)==66
