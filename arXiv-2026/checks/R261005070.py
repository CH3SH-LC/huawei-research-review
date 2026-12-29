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
    assert digest.hexdigest() == "90ebe913748d7998d2160406c9f0ceb9684e9449f4daf26db3faf0cf34aba699"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 15 and "arXiv:2610.05070v1" in pages[0]
    assert '3Huawei Noah’s Ark Lab' in pages[0]
    assert 'each containing 30 problems' in pages[6]
    assert '12 responses per problem and report the average accuracy over these samples and all problems' in pages[6]
    assert 'M = 12 samples per problem' in pages[14] and '∈{0, 1}' in pages[14] and '(29)' in pages[14]
    row = list(map(D,pages[6].split('OG-OPSD ',1)[1].split()[:12]))
    scores = [x for i,x in enumerate(row) if i%4!=3]
    n = 30*12
    gaps=[]
    for score in scores:
        lo,hi=[(score+v)*n/100 for v in (D('-0.05'),D('0.05'))]
        if not any(lo<=k<=hi for k in range(n+1)):
            gaps.append(score)
            print(score,'count bounds',lo,hi)
    assert gaps==[D('58.8'),D('70.2')]
    assert D('78.9') in scores and all(k*1000//n!=789 for k in range(n+1))
    assert [round(D(k)*100/1080,1) for k in (635,758)]==gaps

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R261005070.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
