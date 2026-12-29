# DocRetriever: A Plug-and-Play Framework for Multimodal Document Retrieval with Comprehensive Benchmark
# https://arxiv.org/pdf/2605.30027v1
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'K20.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='d95774c6167d871ea4748496cb68a7698f69c37d776817af1e4eaecd85bb38c3'
with fitz.open(p) as pdf:
 assert len(pdf)==12
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 2, 5, 7, 9]}
def page(n):return text[n]
assert 'Huawei' in page(1)

for n,name,count in [(7,'PromptReps',10),(9,'ColQ.sparse',4)]:
 row=page(n).split(name+' ',1)[1].split()
 *values,avg=map(float,row[:count+1])
 assert max(values)+.05<avg-.05
 print(name,'max',max(values),'avg',avg)
assert 'MultiDocR Multiple 12.2 ✓ 2,441' in page(2) and 'Total Questions 2,581' in page(5)
assert 1535+1046==2581 and 2581-2441==140

