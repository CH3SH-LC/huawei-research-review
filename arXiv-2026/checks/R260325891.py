# https://arxiv.org/pdf/2603.25891v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260325891.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='5c04d9a477c8412409cc243f61f5438d1e7dc7394c86df1bcee88094dc89fa64'
with fitz.open(pdf) as doc:
    assert len(doc)==14
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 5, 8, 12, 13, 14]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R260325891 PDF verified')
assert '157 queries' in p(5) and '303 queries' in p(5) and 'OOD queries 52.5%' in p(13)
assert 'Appendix Table 1' in p(5) and 'Table 4' in p(12)
assert 'Table 5 shows that FSIR-PL' in p(8) and 'BLIP-L PL' in p(8) and 'BLIP-L PL' not in p(14)
assert [n for n in range(304)if round(F(100*n,303),1)==F('52.5')]==[159]
print('OOD %',15700/303,'table implies 159')
