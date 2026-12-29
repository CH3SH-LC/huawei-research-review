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
    assert digest.hexdigest() == "65f74f48287d2d5852c8846a5b0d49f889f3e34942cb4b42ce3553d2a6b8fb41"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 21 and "arXiv:2509.05165v2" in pages[0]
    assert "+15.5 points over PyramidKV" in pages[7]
    t = pages[8]
    def get(name):
        return list(map(D,t.split(name+" ")[1].split()[:7]))
    a,b,c,d = map(get,["KVCompose (ours)","TOVA","DuoAttention","PyramidKV"])
    for row in (a,b,c,d):
        print(row, "mean",sum(row[:6])/6,"gap",a[-1]-row[-1])
        assert abs(sum(row[:6])/6-row[-1])<D("0.10")
    assert a[-1]-d[-1]==D("20.8") and a[-1]-c[-1]==D("15.5")

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R250905165.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
