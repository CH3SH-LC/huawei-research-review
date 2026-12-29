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
    assert digest.hexdigest() == "53df983579737a922776d88ff0050627069f7b1de41fba47193f5aa86f18ceb4"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 49 and "arXiv:2609.07258v1" in pages[0]
    assert 'Huawei Noah’s Ark Lab' in pages[0]
    assert re.search(r'InternVL3\.5-8B \[41\] .{1,105}82\.86 43\.24 -',pages[10])
    assert 'other three bench- marks in Tabs. B.2 to B.4' in pages[19]
    assert 'InternVL3.5-8B' not in pages[21]
    benchmark = ['49.41','41.27','46.48','46.79','42.04','32.85','40.20','43.24']
    values = [benchmark[i] for i in (1,0,3,4,5,7)]
    assert 'InternVL2.5-8B [8] '+' '.join(values) in pages[21]
    print('Table 1: InternVL3.5-8B [41], 43.24. Table B.3: InternVL2.5-8B [8],',*values)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260907258.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
