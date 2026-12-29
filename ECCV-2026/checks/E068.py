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
    assert digest.hexdigest() == "e079f82dcf6cc050e03a9429fc553896d66c4fe968ac2e0b7f44d1499f5022d5"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==19 and 'Huawei' in pages[0]
    assert 'C ∈R3×L' in pages[4] and 'D ∈RL×3' in pages[4]
    assert all(v in pages[5] for v in ['M ∈R3×L','MC† ∈R3×L','FM ∈R3×L'])
    assert '∈R1×L' in pages[9] and 'φ ∈R3×1' in pages[10] and '(11)' in pages[10]
    assert 'L = 31 spectral channels' in pages[11]
    def mul(x,y):
        assert x[1]==y[0]
        return x[0],y[1]
    C=M=(3,31)
    display=(31,3)
    pinv=lambda x:x[::-1]
    MC=mul(M,pinv(C))
    F=mul(pinv(mul(M,display)),MC)
    camera=mul(C,(31,1))
    term=mul((3,1),(1,31))
    print('MC dagger, correction, camera, second term',MC,F,camera,term)
    assert F==MC==(3,3) and F!=C and camera!=term

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E068.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
