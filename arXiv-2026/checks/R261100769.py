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
    assert digest.hexdigest() == "1863076e7060ca7cecc42bb9b586d47e65ba4db9effdc9585e03b03e1f92f4b1"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 36 and "arXiv:2611.00769v2" in pages[0]
        assert "Xinyue Huo" in pages[0] and "Huawei Technologies Ltd" in pages[0]
    text = pages[19]
    assert "Table 4: Benchmark statistics" in text and "#Faces:" in text
    row = text.split("DramaVQA-XL ",1)[1].split()
    n, raw = int(row[0]), row[3]
    assert n == 50 and raw == "1.079,716.9" and raw.count(".") == 2
    corrected = raw.replace(".",",",1)
    proposed = D(corrected.replace(",",""))
    print("Printed:", raw, "possible punctuation repair:", corrected)
    # Optional scale check, assuming four temporal partitions of the same boxes.
    intervals = []
    for name in ("M","L","XL","UL"):
        data = text.split("DramaVQA-"+name+" ",1)[1].split()
        n = int(data[0].replace(",",""))
        v = proposed if name == "XL" else D(data[3].replace(",",""))
        lo,hi = (v-D(".05"))*n, (v+D(".05"))*n
        print(name, n*v, "range",lo,hi)
        intervals.append((lo,hi))
    assert max(a for a,b in intervals) <= min(b for a,b in intervals)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R261100769.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
