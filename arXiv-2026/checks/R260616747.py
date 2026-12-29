# Public author manuscript https://arxiv.org/pdf/2606.16747v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260616747.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a8b08ef5560735f3427b8ac42402b07f264029904af4e0e25f5b20672102d3cd'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

assert '64.08%' in p(9) and 'on an RTX 5080' in p(9)
assert 'GTX 1660 Super' in p(10) and 'average frame time reduction of 54.0%' in p(10)
assert 'up to 64% on legacy hardware' in p(11)
t=p(10).split('Desktop Engine')[1].split('Table 2.')[0]
rows=[r.split()[:9] for r in re.split(r'[(][0-9]+[)] ',t)[1:]]
q=[100*(1-float(r[4])/float(r[1]))for r in rows]
assert len(q)==10 and round(sum(q)/10,1)==54.0
assert 'Hairball (136) 58.8 11.3 - 47.6 2.7' in t and 1-2.75/11.25>.75
print('Legacy reductions',q,'mean',sum(q)/10)
