from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A053.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='d5b111125c6f84474a51a04c71315c42fba7286df5a5e1f358082ca792a28a2b'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).split('Abstract')[0].lower()
assert '0.62 1.83 1.90 1.78' in p(6) and '0.65 2.38 2.48 2.17' in p(6)
assert 'Table 4, MemGuide consistently improves human-judged' in p(6)
for a,b,c,x in [(.62,1.83,1.90,1.78),(.65,2.38,2.48,2.17)]:
 m=(a+b+c)/3
 assert x-m>.32
 print(m,x)
assert '0.74 to 0.41' in p(7) and '3.19 to 4.30' in p(7)
assert '0.64 0.74 0.41 0.57 0.70 0.80 0.66 0.63' in p(7) and '3.54 1.20 4.70 5.04 3.19' in p(7)
assert 'LLaMA3-8B 5.09 6.34' in p(6) and '5.05 →6.34' in p(7)
assert 'Avg. intents per individual 5.45' in p(3) and 'at least six task intents (Table 2)' in p(4)
print(.66-.41,3.54-3.19,6.34-5.09,5.45<6)
