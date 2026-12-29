from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A051.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='5e1d5ff4a72a436619a914b554247f99b69a061f530006075a7a39f110aebf0b'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).split('Abstract')[0].lower()
assert '63.2 10.2 60.4 10.8 56.3 8.7' in p(5) and '13.6 (3.8↑)' in p(5)
assert '2.3 to 5.9 points in directional' in p(6)
a=re.findall(r'(\d+\.\d) \((\d+\.\d)↑\)',p(5).split('Table 1:')[0])
d=[round(float(x)-b,1) for (x,_),b in zip(a,[63.2,10.2,60.4,10.8,56.3,8.7])]
assert d==[2.3,5.2,5.9,2.8,6.8,4.6]
print(d[::2],d[1::2])
