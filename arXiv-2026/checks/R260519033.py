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
    assert digest.hexdigest() == "01c3bec9bae93fe7511d3c8c47a9110b84740206e99f1dcc40c550e9a8e333bc"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 22 and "arXiv:2605.19033v1" in pages[0]
    assert '2Huawei Technologies Canada' in pages[0]
    refs=[pages[8].split(f'[{n}] ',1)[1].split('ECCV, 2024.',1)[0] for n in [11,12]]
    assert refs[0]==refs[1] and 'Yihan Hu' in refs[0] and 'motion planning' in refs[0]
    print('References 11 and 12:',refs[0])

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260519033.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
