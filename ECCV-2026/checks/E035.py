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
    assert digest.hexdigest() == "3755d3ec94bd1991b18fdceec6262829d8cf1728adc9ebd788166c81d89868ee"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==17 and 'Huawei' in pages[0]
    assert "average score across all datasets" in pages[11]
    assert "slightly better than GPTQ on average" in pages[13]
    t = pages[12]
    def row(marker):
        return list(map(D,t.split(marker)[1].split()[:7]))
    gptq = row("GPTQ Group-128 2 ")
    flat = row("FlatQuant Per-Channel 2 ")
    ours = row("GloBitQ Per-Channel 2.01 ")
    def avg(v):
        return sum(v[:6])/6
    print("GPTQ, FlatQuant, GloBitQ", *map(avg,(gptq,flat,ours)))
    for base in (gptq,flat):
        print("Printed gap and equal-weight gap",ours[-1]-base[-1],avg(ours)-avg(base))
    assert flat[-1]<gptq[-1] and avg(gptq)<avg(flat)<avg(ours)
    diff = [2*f-g for f,g in zip(flat,gptq)]
    print("Twice FlatQuant minus GPTQ",diff)
    assert min(diff[:6])-D("0.3") > diff[-1]+D("0.3")

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E035.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
