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
    assert digest.hexdigest() == "3d7e3a30a3bc28b7c5d5c29486720a2c284201ab637c73bc7a02116cb67395a5"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 11 and "arXiv:2610.03063v1" in pages[0]
    assert 'Huawei Technologies' in pages[0]
    assert 'Qwen3-4B 60.92 71.43 65.76 43.66 73.12 54.67 84.75 86.09 85.41 60.92 80.67 74.58 HA-GRM (SFT) 78.91 56.86 66.10 71.61 69.38 70.48 81.61 52.33 65.09' in pages[4]
    assert '91.98 77.20 83.94 85.88 71.58 78.08' in pages[4]
    def h(p,r):
        return 2*p*r/(p+r)
    for t in ['60.92 80.67 74.58 78.08','81.61 52.33 65.09 83.94']:
        p,r,f,full=map(D,t.split())
        e=D('0.005')
        assert h(p+e,r+e)<f-e
        print(t,'harmonic mean',h(p,r),'printed vs conditional gain',full-f,full-h(p,r))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R261003063.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
