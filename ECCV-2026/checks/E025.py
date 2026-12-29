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
    assert digest.hexdigest() == "a9ba3ec8713e64d28db52d115060701dd51716874ce7fd5b752d7faa0b820727"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==20 and 'Huawei' in pages[0]
    assert "Swin-Tiny backbone is used as the baseline" in pages[8]
    t = pages[10]
    def extract(marker):
        return list(map(D,t.split(marker)[1].split()[:5]))
    b = extract("Single-task full fine-tuning − ")
    multi = extract("Multi-task full fine-tuning − ")
    poly = extract("Polyhistor [40] NIPS 22 ")
    eps = D("0.005")
    def score(row,s):
        return 25*sum(d*((a+s*d*eps)/(v-s*d*eps)-1) for a,v,d in zip(row,b,[1,1,1,-1]))
    for row in (multi,poly):
        print("Printed, minimum, point, maximum",row[-1],*[score(row,s) for s in (-1,0,1)])
    assert multi[-1]+eps < poly[-1]-eps and score(multi,-1)>score(poly,1)
    assert score(multi,-1)>multi[-1]+eps
    assert "N = 64 13.79M+8.07%" in pages[12] and "marginal gains (+8.04%)" in pages[12]
    print("64 experts, table and discussion", "8.07%", "8.04%")

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E025.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
