# Public author manuscript https://arxiv.org/pdf/2602.06159v3
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260206159.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='ef263fab6d5a9998d80a961b0810bbd223ba7d03c91e01be1de00a934ee6acc5'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

s=p(11).split('Category pca8 (×1)')[1].split('Ours ')[1].split('mIoU (Avg)')[0]
rows=re.findall(r'([A-Za-z ]+?) ((?:0[.][0-9]{4} ){6})',s)
assert len(rows)==14
z={k.strip():list(map(float,v.split())) for k,v in rows}
winners=[k for k,v in z.items() if sum(x>v[-1] for x in v)<2]
assert winners==['Road','Fence','Vegetation','Sky','Bicycle']
assert 'Bicycle, and Side- walk' in p(11)
print(winners,[sum(x)/14 for x in zip(*z.values())])

assert 'All video generation baselines are fine-tuned on the same training set' in p(6)
assert '†: fine-tuned on same data as DwD' in p(8)
assert 'C-T2.5 Edge 98.61 93.60 112.38 22.82 37.44 C-T2.5 Edge† 98.73 94.37 112.58 21.22 32.59' in p(8)
assert 'pre-trained Edge variant after fine-tuning on nuPlan data' in p(8)
assert 'Edge†-conditioned (nuPlan-finetuned) edge map 29.0 Edge-conditioned (off-the-shelf) edge map 29.6' in p(12)
print('Two distinct Edge baselines confirmed')
