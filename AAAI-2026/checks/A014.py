from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A014.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='852c5ae0538c7ac3c3e0071bf8742116af3015610213bc131468e9c4099cf10e'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1).split('Abstract')[0]
assert 'Setup A (equal-weight' in p(7) and 'Dynamic Fu- sion Weight (-α)' in p(7)
assert 'A CoDe 35.2 57.6 29.9 32.4 90.8 67.0 52.2 B -α 34.9 57.5 32.1' in p(7)
print(sum([35.2,57.6,29.9])/3,sum([34.9,57.5,32.1])/3)
