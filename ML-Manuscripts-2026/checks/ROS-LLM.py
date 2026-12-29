# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'ROS-LLM.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='eab834c307898df7fa2cbf07413cb41b0fbe035613790f1de31bbb4cebcf4e73'
print('ROS-LLM PDF verified')
rounds=[[2,9],[4,8]]
best=-math.inf
for group in rounds:
 r=min(group)
 if r>best:best=r
values=sum(rounds,[])
print('min, retained, max',[x/10 for x in [min(values),best,max(values)]])
assert min(values)<best<max(values)
