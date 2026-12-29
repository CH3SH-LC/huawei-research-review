from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A050.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='c8b013009ede57144b8eb6e2457d0f1206c6ba1b4a2f7ed925dd183f4923ab12'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).split('Abstract')[0].lower()
assert 'AvatarBooth (Avrahami et al. 2023)' in p(6) and 'AvatarBooth (Zeng et al. 2023)' in p(6)
assert re.search('Avrahami,.{1,138}2023. Break-A-Scene',p(8))
assert re.search('Zeng,.{1,110}2023. AvatarBooth',p(9))
print('Avrahami: Break-A-Scene / Zeng: AvatarBooth')
