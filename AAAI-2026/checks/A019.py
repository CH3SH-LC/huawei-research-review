from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A019.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='3eff6572943dfed8091a06477d660deccef13876a321d9505c5057f8bfc49929'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1).split('Abstract')[0]
assert 'across all met- rics' in p(6) and 'highest ArtFID' in p(7)
assert 'VideoPainter 0.9958 325.4 24.54 12.95' in p(5) and 'O-DisCo-Edit 0.9978 77.03 26.43 12.18' in p(5)
assert 'ArtFID↓' in p(5) and 'Senorita 0.9960 7.979' in p(5) and 'O-DisCo-Edit 0.9954 7.292' in p(5)
print(round(12.95-12.18,2),7.292<7.979)
