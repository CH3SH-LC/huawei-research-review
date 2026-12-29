from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A007.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='818b5768154daac595802abffe69602d93fe87d35438d7dc6eefcf0e6e290868'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1).split('Abstract')[0]
assert '2.25% log loss reduction' in p(1) and 'logloss drops by up to -1.6%' in p(6)
assert re.search(r'DIEN .{0,26}0.2737.{0,97}0.2676.{0,115}-2.25%',p(6))
a,b=.2737,.2676
lo,hi=(1-(b+.00005)/(a-.00005))*100,(1-(b-.00005)/(a+.00005))*100
assert 1.65<lo<2.25<hi
print(lo,hi)
