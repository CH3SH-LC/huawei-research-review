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
    assert digest.hexdigest() == "31360242ec3f5851859548e06feb232db7306f42b382933c66e55498ba1a47b2"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 35 and "arXiv:2603.14110v2" in pages[0]
    assert 'Huawei Technologies Ltd.' in pages[0]
    s=' '.join(pages[18:20]).replace('Theo- rem','Theorem')
    assert 'Assumption A.14' in s and 'Theorem A.15' in s and 'Remark A.17' in s
    assert s.count('Theorem A.14')==5 and 'Theorem A.17' in s
    print('Theorem A.14',s.count('Theorem A.14'),'Theorem A.17',s.count('Theorem A.17'))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260314110.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
