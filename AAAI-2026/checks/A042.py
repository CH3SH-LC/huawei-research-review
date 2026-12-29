from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A042.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='a71cb03a959dca39eb577785ef15b62c694ab8b890f52b93cca85144c4318280'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).split('Abstract')[0].lower()
assert 'LSG−AKT is set to 0.05' in p(5) and 'set to match the one used in LSG−AKT' in p(5)
assert 'τ ′ = 20.0 for all datasets' in p(7) and .05*20==1
assert 'SE-VPR (Idx 4)' in p(6) and '+4.65% on ImageNetA' in p(6)
assert 'Only Text 57.91±0.55 68.56±0.66' in p(7) and 'SE-VPR (Ours) 65.09±0.48 74.45±0.76' in p(7)
for x,y in [(57.91,65.09),(68.56,74.45)]:
 assert abs(y-x-4.65)>1 and abs(100*(y-x)/x-4.65)>1
 print(y-x,100*(y-x)/x)
