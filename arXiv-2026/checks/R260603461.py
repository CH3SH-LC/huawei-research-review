# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260603461.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == '86e9234657a6a0599863f86555d0023d07f1c7521d8c0b919f806612955d915c', 'PDF version mismatch'
print('R260603461', 'PDF SHA-256 OK')
# Tables 1 and 6 in tenths of a percentage point, passed groups.
table1 = [[56,86,86,105],[155,172,195,206]]
table6 = [[56,86,86,105],[154,172,195,206]]
assert [(i,j) for i in (0,1) for j in range(4) if table1[i][j]!=table6[i][j]]==[(1,0)]
assert table1[1][0]==155 and table6[1][0]==154
print('gains to 19.5 (pp)',[(195-t[1][0])/10 for t in (table1,table6)])

counts=[8270,5936,593,32]
n=sum(counts)
assert n==14831 and 15389-n==558
assert [round(100*x/n,1) for x in counts]==[55.8,40,4,.2]
shares=[round(sum(counts[:2])*100/d,1) for d in [n,15389]]
assert shares==[95.8,92.3]
drops=[x-y for x,y in zip(table1[1],[105,112,154,191])]
assert drops==[50,60,41,15] and drops[2]+1<50
assert 191-172==19 and 191-176==15
print(n,shares,[x/10 for x in drops],round(1500/206,1))
