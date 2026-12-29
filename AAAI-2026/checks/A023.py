from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A023.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='8a579be4c54c4e2b33ce0707e1782675cba502672e499d0f997344c1dd9813c9'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1).split('Abstract')[0]
assert 'Recompute 25.06 19.94 37.70' in p(6) and '33.98-3.75' in p(6)
assert 'rows 9 and 11' in p(7) and 'absence of the middle KV Cache yields slightly better' in p(7)
assert '9 SamKV - 10.54 9.49 21.68 16.99 14.68' in p(7) and '11 10.63 9.59 23.62 16.14 15.00' in p(7)
a,b=sum([10.54,9.49,21.68,16.99])/4,sum([10.63,9.59,23.62,16.14])/4
assert round(b-a,2)==.32 and 33.975-37.705> -3.745
print(a,b,round(33.98-37.70,2))
