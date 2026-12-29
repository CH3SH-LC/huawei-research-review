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
    assert digest.hexdigest() == "ae2451240430003bbe6fcbb63f839d2d71942e9750da5c4ff51561b309a2a8c1"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 11 and "arXiv:2605.27374v1" in pages[0]
    assert 'Huawei Noah’s Ark Lab' in pages[0]
    assert 'Item ✓ ✗ 17.94% 0.0853 Averaged-user ✓ Average 18.99% 0.0991 Generated-user ✓ Generated 20.21% 0.1016' in pages[8]
    assert '+2.27% Recall@10 and +19.1% NDCG@10 over the best baseline' in pages[8]
    for row in ['17.94 0.0853','18.99 0.0991']:
        r,n=map(D,row.split())
        print(row,'recall pp',D('20.21')-r,'relative recall and NDCG %',100*(D('20.21')/r-1),100*(D('.1016')/n-1))
    assert round(100*(D('.1016')/n-1),2)==D('2.52')

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260527374.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
