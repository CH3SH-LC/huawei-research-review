from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A076.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='2dc553b224f9b48d92e26ac2253834be055415b64dfe6f2fc9f18727522a42d2'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1)[:1150].lower()
assert 'outperforms other methods across all metrics' in p(6)
t=p(6).split('Table 1:')[0]
r=[list(map(float,v.split())) for v in re.findall(r'(?:\d+\.\d{3} ){6}\d+ ',t)]
assert len(r)==24 and 'LookFlow 60.815' in t
for i in range(3):
 ranks=[1+sum(x[j]*s>r[-3+i][j]*s for x in r[i::3]) for j,s in enumerate([-1,1,-1,-1,1,1])]
 assert ranks.count(1)==[2,5,4][i]
 print(ranks)
