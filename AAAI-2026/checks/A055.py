from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A055.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='02944e62062fbee9082f207e61486a2bf0ca591ca57cb23c43ee68f4675fbc1c'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).split('Abstract')[0].lower()
assert p(7).count('MANIOA')==2 and '5.8% MANIQA' in p(7)
assert '0.717 65.94 0.509 0.652 81.78' in p(7) and 'MoR-full 0.717 0.509 81.78' in p(7)
print('MANIOA x 2, matching MANIQA 0.509')
