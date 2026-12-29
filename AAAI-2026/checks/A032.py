from pathlib import Path
import sys,hashlib,fitz,re
if not __debug__:raise RuntimeError('run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'A032.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='62e6ac1babc9d0d3fcae8feb4a956faf7a788aff285e32eb2f27a3cac6d5ff99'
with fitz.open(pdf) as doc:
 pages=['']+[' '.join(pg.get_text().split()) for pg in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1).split('Abstract')[0]
assert '66.1 and 79.4' in p(5)
assert 'iou0.4, Co-DINO-L, no fine-tuning) Ours - 66.1 79.3' in p(6)
assert 'iou0.4, Co-DINO-L) - 66.1 79.3' in p(7)
assert 'DeepSORT(Veeramani, Raymond, and Chanda 2018)' in p(6) and 'sorting haploid maize seeds' in p(8)
assert p(6).count('Zhang, Wang, and Zhang 2023) CVPR2022')==2 and '2023. Motrv2:' in p(9)
u=p(7).split('UAVDT-MOT test set')[1].split('BDD100K')[0]
rows=re.findall(r'([^ ]+\(iou0\.[45], [^)]+\)) - (\d+\.\d) \d+\.\d - - (\d+) (\d+) (\d+) (\d+)',u)
assert len(rows)==12
for name,v,tp,fn,fp,sw in rows:
 score=100*(1-(int(fn)+int(fp)+int(sw))/(int(tp)+int(fn)))
 assert int(tp)+int(fn)==340906
 if name=='SAM2MOT(iou0.4, Grounding-DINO-L)':
  assert v=='60.9' and round(score,1)==61.0
  print(name,score)
 else:assert round(score,1)==float(v)
