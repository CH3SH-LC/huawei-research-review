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

# 补充核验 / Additional checks for the same source file.
"""Read the signed PDF, verify its version and check printed values locally.
用 PyMuPDF 核对署名作者稿和指定表格。脚本只读 PDF，不调用任何模型。
"""
from pathlib import Path
from decimal import Decimal as D, ROUND_HALF_UP
import hashlib
import re
import sys
import fitz


def check(pdf):
    with Path(pdf).open("rb") as stream:
        digest = hashlib.sha256()
        for block in iter(lambda: stream.read(262144), b""):
            digest.update(block)
    assert digest.hexdigest() == "d95774c6167d871ea4748496cb68a7698f69c37d776817af1e4eaecd85bb38c3"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 12 and "arXiv:2605.30027v1" in pages[0]
    assert 'Huawei Technologies Co., Ltd' in pages[0]
    p=pages[11]
    assert 'Arxiv. Chart. Info. MP-Doc. Plot. Slide.' in p
    assert 'poorly on ArxivQA' in p and 'we exclude it from evaluation' in p
    tab=p.split('Table 10:',1)[0]
    rows=[list(map(D,t.split()))for t in re.findall(r'(?:\b\d{1,2}\.\d\b\s*){10}',tab)]
    assert len(rows)==15
    for r in rows:
        all9=sum(r[:-1])/9
        excl=(sum(r[:-1])-r[3])/8
        assert abs(excl-r[-1])>1
        print('Arxiv, nine, eight, printed:',r[3],all9,excl,r[-1])
    assert round(sum(rows[0][:-1])/9,1)==rows[0][-1]==D('49.3')

if __name__=='__main__':
    check(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'K20.pdf')
