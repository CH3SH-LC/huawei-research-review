from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A077.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='dce7cf301f44e8f83f33ea633ce6e30d2ea8d6ac3ae5de50b4579cd1180ec0a5'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'huawei' in p(1)[:1150].lower()
assert 'The AAAI Fall Symposium Series (FSS-26)' in p(1) and '1 Introduction' in p(1)
outline=list(map(int,re.findall(r'Section (\d)',p(2).split('2 E2E AI ADS Testing')[0])))
heads=[(2,'2 E2E AI ADS Testing'),(3,'3 Risk Acceptance Criteria'),(6,'4 Arguing Residual Risk Assessment'),(7,'5 Related Work'),(8,'6 Limitations and Discussion'),(8,'7 Conclusion and Future Work')]
assert outline==list(range(1,7))
for old,(page,label) in zip(outline,heads):
 assert label in p(page) and old+1==int(label[0])
 print(old,label)
