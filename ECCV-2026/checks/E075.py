"""Read the signed PDF, verify its version and check printed values locally.
用 PyMuPDF 核对会议 PDF 与原文定位。脚本只读 PDF，不调用任何模型。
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
    assert digest.hexdigest() == "94c6d68c4356fbca9c1a572f1f5f8589311a3138812ae6986620ebb88b9b7e8c"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==19 and 'Huawei' in pages[0]
    assert '20 independent trials' in pages[13] and 'lines fail (10%)' in pages[13]
    assert '0.35 0.55 0.20 0.50 0.40 0.00 0.33' in pages[14]
    assert 'Diffusion Policy 0.40 0.60 0.50 0.30 0.10 0.03 0.32' in pages[14]
    assert 'EchoVLA (Ours) 0.45 0.70 0.50 0.40 0.50 0.10 0.44' in pages[14]
    assert '(Sec. ??)' in pages[4]
    attainable=[(D(i)/20).quantize(D('.01'),rounding=ROUND_HALF_UP) for i in range(21)]
    assert D('.03') not in attainable
    print('First rates',*attainable[:3],'RK gaps',D('.50')-D('.40'),D('.50')-D('.10'))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E075.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
