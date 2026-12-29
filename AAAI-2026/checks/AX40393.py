from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'AX40393.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='f70cca5f74750efd57999adf098a53b152643f097cd1f1a10e52e639121355e3'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1)[:1150].lower()
assert 'Assistant Count 160,619 119,370 Assistant Tokens 1,644 119,511' in p(2)
assert 'Assistant Count 18,083 13,238 Assistant Tokens 18,515 13,262' in p(2)
assert 'Assistant Avg Length 1.024 1.001' in p(2) and 'Assistant Avg Length 1.024 1.002' in p(2)
assert [round(x/y,3) for x,y in [(1644,160619),(119511,119370),(18515,18083),(13262,13238)]]==[.010,1.001,1.024,1.002]
assert 'our base model, Qwen-2.5- 3b' in p(6) and 'Qwen-2.5' not in p(6).split('Table 2:')[0]
print(1644/160619,[160619*x for x in [1.0235,1.024,1.0245]])
