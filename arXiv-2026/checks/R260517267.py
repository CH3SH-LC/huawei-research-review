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
    assert digest.hexdigest() == "66defc3df4f4dd097fb4c215cec2b682af88fc28da8b9671c9d824f5d53d0447"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 12 and "arXiv:2605.17267v4" in pages[0]
    from math import log2
    assert 'Yichao Wang Yong Liu Huawei Technologies Ltd. Singapore' in pages[0]
    assert 'using the last interaction for testing' in pages[4]
    assert 'HIT@K and NDCG@K' in pages[4]
    assert 'GRU4Rec BERT4Rec SASRec' in pages[5]
    for name in ['Sport','Toys']:
        section=pages[5].split(name+' HIT@5')[1]
        vals=[float(re.search(metric+r' \d\.\d{4} (\d\.\d{4})',section)[1]) for metric in ['HIT@10','HIT@20','NDCG@10','NDCG@20']]
        a,b,c,d=vals
        low=(b-a-.0001)/log2(21)
        high=d-c+.0001
        assert low>high
        print(name,vals,'NDCG increase required / allowed',low,high)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260517267.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
