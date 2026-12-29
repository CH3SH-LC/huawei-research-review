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
    assert digest.hexdigest() == "8a5aac0f22e2028c21f4d37331b415e7b9c590526b35eacec9e35c318904515d"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==17 and 'Huawei' in pages[0]
    from math import sqrt, cos, pi, isclose
    assert all(q in pages[3] for q in ("normalization factor", "(1)", "(2)"))
    assert all(q in pages[8] for q in ("FFT", "(11)", "(12)", "(13)"))
    # Transcription from the signed PDF, pages 4 and 9. Check symbols in the crops.
    x = (1,0,0,0)
    y = x[::2] + x[1::2][::-1]
    assert x == y
    # For this input the unscaled DFT has real part 1 and imaginary part 0 for every k.
    required = []
    for k in (0,1):
        alpha = sqrt((1 if k==0 else 2)/len(x))
        direct = alpha*sum(v*cos(pi*k*(j+0.5)/len(x)) for j,v in enumerate(x))
        unscaled = cos(k*pi/(2*len(y)))
        required.append(direct/unscaled)
        print("k, direct DCT, unscaled Eq.13, required FFT scale", k,direct,unscaled,required[-1])
    assert not isclose(*required)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E009.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
