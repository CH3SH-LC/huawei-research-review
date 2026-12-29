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
    assert digest.hexdigest() == "abe76c97a2b342d12ba668f5f5697f46b60a9a3c29e8201c21cc2c3887587937"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 11 and "arXiv:2608.01178v2" in pages[0]
    assert 'Pengting Luo Huawei Technologies Ltd' in pages[0]
    ref = pages[4].split('exploration step budget',1)[1].split('4 Experiments',1)[0]
    assert 'supplementary material Algorithm ??' in ref.replace('- ', '')
    print(ref)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260801178.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
