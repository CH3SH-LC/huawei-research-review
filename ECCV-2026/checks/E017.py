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
    assert digest.hexdigest() == "a0da48c66bc7d7d8da11ae8ea5c5d016e463fba320c71986a0ccd9e68568ffce"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==19 and 'Huawei' in pages[0]
    t = pages[10]
    for anchor in ["Fig. 5: L1 Score vs. Output Token Cost", "combined textual and visual output token count"]:
        assert anchor in t
        print(anchor)
    # Visual transcription only. Inspect the image in the hash-verified PDF.
    print("Read Figure 5 on page 11. Confirm the axis unit visually.")
    print("Average seconds per Sample, L1")
    for point in [(30.16,0.074),(36.87,0.067),(53.63,0.058),(79.69,0.049)]:
        print(*point)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E017.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
