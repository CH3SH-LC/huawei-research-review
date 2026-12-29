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
    assert digest.hexdigest() == "055b3f118f86612f7e106fe6d5ad5af2880f18ea87cb9a4cf97114f69be75383"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 17 and "arXiv:2601.03703v2" in pages[0]
    assert 'Huawei Technologies' in pages[0]
    assert 'corresponding to Table 1' in pages[12]
    for p in (4,6):
        assert '49.37 9962' in pages[p]
    assert '46.24 13373' in pages[4] and '10585 13373' in pages[13]
    row='12361 12991 10416 15377 5580 15064 2132 13766 17114 9291 11409'
    assert row in pages[13]
    values=list(map(int,row.split()))
    avg=D(sum(values[:-1]))/10
    assert round(avg)==values[-1]!=9962
    print('Table 3 mean',avg,'savings (%)',*[round(100*(1-D(v)/13373),2) for v in (9962,11409)])

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260103703.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
