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
    assert digest.hexdigest() == "c08d847a5705e01662bc7961d84886f9631b03ff7652d51568ba07e5c6e0baac"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 59 and "arXiv:2611.15309v2" in pages[0]
    assert "Huawei Taylor Lab" in pages[0]
    assert "three runs per problem" in pages[5]
    assert "sample standard deviation" in pages[31]
    t = pages[32].replace(",","")
    for task,j in [("Heilbronn-Conv.",0),("TXN",4)]:
        part = t.split(task+" Mean ")[1].split()
        assert part[10]=="Best" and part[21]=="Std"
        mean,best,sd = [D(part[j+k]) for k in (0,11,22)]
        def radius(x):
            return D("0.5")*D(10)**x.as_tuple().exponent
        gap = abs(best-mean)-radius(mean)-radius(best)
        minimum = D(3).sqrt()*gap/2
        maximum = sd+radius(sd)
        print(task,mean,best,sd,"minimum gap",gap,"SD lower bound",minimum,"printed upper bound",maximum)
        assert minimum>maximum

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R261115309.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
