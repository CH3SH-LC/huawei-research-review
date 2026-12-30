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
    assert digest.hexdigest() == "c0cb6101b79f1a301114162a29c423a488a1350b5cb4452be8800dd5c1702e47"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 9 and "arXiv:2601.14594v2" in pages[0]
    assert 'Huawei Technologies' in pages[0] and '3.18%' in pages[1]
    for n in [4,6]:
        assert '68.20 74.25' in pages[n] and '72.67 77.43' in pages[n]
    assert '+4.47 +3.14 +3.82' in pages[4]
    diff=D('77.43')-D('74.25')
    assert diff-D('.01')>D('3.145')
    print('Chinese subset gain (pp)',diff)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260114594.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
