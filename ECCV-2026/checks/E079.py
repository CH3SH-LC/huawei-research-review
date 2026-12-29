# Proceedings PDF https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9960.pdf
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'E079.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a880e9412fd4b435d5022d73547b9e7e70da4ec624e09e6750a5d1bc50f9c105'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)

from decimal import Decimal as D
rows=[[int(D(x)*100) for x in row.split()[:5]] for row in re.findall(r'× ((?:\d+\.\d+ ){6}\d+\.\d+)',p(10))]
assert len(rows)==16 and rows[7]==[3140,3118,3126,2815,3060]
assert all(abs(sum(x[:4])-4*x[4])<=2 for i,x in enumerate(rows) if i!=7)
print('YOSO mean',sum(rows[7][:4])/400)
# Work in hundredths. If common nonnegative category weights sum to one,
# each weighted residual (average minus score) must be within +/-1.
terms=[(7,17),(6,35),(8,-107),(10,60)]
d=[sum(c*(rows[i][4]-rows[i][j]) for i,c in terms) for j in range(4)]
assert d==[240,226,220,225] and min(d)>sum(abs(c) for i,c in terms)
assert 'SDXL-Lighting [13]' in p(9) and 'Sdxl-lightning' in p(16)
print('Residuals in hundredths',d,'tolerance',sum(abs(c) for i,c in terms))

# 补充核查 / Additional checks for the same PDF.
# Proceedings PDF https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/9960.pdf
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'E079.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a880e9412fd4b435d5022d73547b9e7e70da4ec624e09e6750a5d1bc50f9c105'

with fitz.open(pdf) as doc:
 def p(n):return ' '.join(doc[n-1].get_text().split())
 pages={i+1:p(i+1) for i in range(len(doc))}
def p(n):return pages[n]
assert 'Huawei' in p(1)


assert 'N512 + N1024 logSNR1 Speedup' in p(13)
assert 'decreasing logSNR1 shifts the computational budget toward the lower resolution, yielding a higher speedup' in p(13)
rows=sorted([(float(t),int(lo),int(hi),float(speed)) for lo,hi,t,speed in re.findall(r'([123]) [+] ([123]) (-?\d+\.\d{2}) (\d+\.\d{2})×',p(13))],reverse=True)
assert rows==[(0.,3,1,2.54),(-2.5,2,2,1.68),(-6.,1,3,1.25)]
assert all(lo+hi==4 for t,lo,hi,s in rows)
assert all(a[0]>b[0] and a[1]>b[1] and a[3]>b[3] for a,b in zip(rows,rows[1:]))
print('threshold, low steps, high steps, speedup',rows)
