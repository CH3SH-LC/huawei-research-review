from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A066.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='f9b523e542350cd32416ca0d803a3cc68065ef6b645eba4a5523b07a7fd41478'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1)[:1150].lower()
assert 'across all model scales, datasets, and data distributions' in p(5)
assert 'three public benchmarks' in p(1) and 'four benchmark datasets' in p(2)
rows=[list(map(float,s.split())) for s in re.findall(r'(?:[×]|Avg\.) ((?:\d+\.\d\d ){12})',p(5).split('Table 1:')[0])]
assert len(rows)==15
losers=[(i,j) for i,r in enumerate(rows) if i%5!=4 for j in (0,4,8) if r[j+3]<max(r[j:j+3])]
assert len(losers)==7
for i in (0,5,10):
 for j in (0,4,8):
  a=[sum(r[j+c] for r in rows[i:i+4])/4 for c in range(4)]
  assert a[3]>max(a[:3])
assert rows[4][1]==89.97 and abs(sum(r[1] for r in rows[:4])/4-89.7175)<1e-6
assert 'in all scenarios, HIFIrand performs the worst' in p(6) and '85.55 88.94 86.61' in p(6) and '85.42 89.08 85.98' in p(6)
print(losers,89.7175,92.03-73.70)
