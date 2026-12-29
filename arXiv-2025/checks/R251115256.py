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
    assert digest.hexdigest() == "c1d97294a4ca5b04737ec90afd52031bfbf6f033481f3b5eb8fb8ae700660892"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 11 and "arXiv:2511.15256v1" in pages[0]
    for page,marker in [(1,"GRPO-RM"),(5,"CIFAR0-100"),(5,"CIFAR-100"),(6,"GRPO-RM"),(7,"GPRO-RM"),(7,"GRPO-RM")]:
        assert marker in pages[page-1]
        print(page,marker)
    t = pages[5]
    for j in range(2):
        pairs = [("94.55","95.78"),("68.87","74.41"),("43.44","46.42"),("58.67","65.96")] if j==0 else [("94.39","95.81"),("71.32","78.48"),("89.76","89.03"),("58.59","66.36")]
        assert all(a in t and b in t for a,b in pairs)
        print(["SR","kNN"][j],sum(D(b)-D(a) for a,b in pairs)/4)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R251115256.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
