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
    assert digest.hexdigest() == "a61627fad76010bd1a26b040a6f26b0dcf286d7619d81e7afbf0505e3bceb715"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==19 and 'Huawei' in pages[0]
    t = pages[10]
    assert "across most categories" in t and "AR baseline (78.9)" in pages[11]
    def row(marker):
        return list(map(D,t.split(marker)[1].split()[:8]))
    ar = row("28.65 1216.9 78.9 ± 1.0 ")
    tuned = row("26.52 1122.3 79.9 ± 1.0 ")
    darl = row("12.61 519.3 81.7 ± 1.0 ")
    for base,wins in ((ar,3),(tuned,4)):
        delta = [d-b for d,b in zip(darl,base)]
        print("DARL minus AR",delta)
        assert sum(x>0 for x in delta)==wins and sum(x>=0 for x in delta)<=4
    print("Time ratio", D("28.65")/D("12.61"))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E028.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
