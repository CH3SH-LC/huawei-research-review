# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'Recurrence.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='661c647bb02131646dd0f1172b3adbf6afd8bcfcd389a36c8d3f40bfddd823b7'
print('Recurrence PDF verified')
def inv(a):return {(y,x) for x,y in a}
def comp(a,b):return {(x,z) for x,y in a for t,z in b if t==y}
def product(a,b):return {(x,y) for x in a for y in b}
def intersect(a,ap,b,bp):return a&b,(ap&b)|(a&bp)
def evaluate(events,po,fences,new):
 ident={(x,x) for x in events}
 def mark(a):return {(x,y) for x,y in a if x in new or y in new}
 pp=mark(po)
 pairs=comp(po,inv(po))
 pairs_p=comp(pp,inv(po))|comp(po,inv(pp))
 guard=product(fences,fences)
 guard_p=product(new&fences,fences)|product(fences,new&fences)
 a,ap=intersect(pairs,pairs_p,guard,guard_p)
 b,bp=intersect(a,ap,ident,mark(ident))
 r,rp=a-b,(ap-b)|(a-bp)
 if not new:print(dict(original_unmarked_R=sorted(r)))
 else:print({k:sorted(v) for k,v in zip(('po','A','A_mark','B','B_mark','R','R_mark'),(po,a,ap,b,bp,r,rp))})
 return r,rp
old={'x','y'}
new={'z'}
po0={('x','y')}
po=po0|product(old,new)
assert not evaluate(old,po0,old,set())[0]
bad={('x','y'),('y','x')}
assert evaluate(old|new,po,old|new,new)==(bad,bad)
def merge(x):return 'P' if x in old else x
collapsed={(merge(x),merge(y)) for x,y in po}
assert collapsed=={('P','P'),('P','z')}
for fences in ({'P','z'},{'z'}):
 assert evaluate({'P','z'},collapsed,fences,new)==(set(),set())
