from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A067.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='eb220e75d41c3a428c9bea87da9a89261b77e17b88a68e4c2b8be26756322bab'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1)[:1150].lower()
rows=[list(map(float,re.findall(r'0\.\d{4}',t)[:14])) for t in p(4).split('Table 1:')[0].split('Overall ')[1:]]
assert len(rows)==4
d=[j for j in range(14) if abs(sum(r[j] for r in rows[:3])/3-rows[3][j])>.0001]
assert d==[8,9] and rows[3][9]>max(r[9] for r in rows[:3])+.0001
assert 'LongMenEval-s LongMenEval-m' in p(5) and 'LongMemEval' in p(5)
print([sum(r[j] for r in rows[:3])/3 for j in d],rows[3][8:10])
