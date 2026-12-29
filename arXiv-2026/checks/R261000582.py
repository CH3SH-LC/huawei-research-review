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
    assert digest.hexdigest() == "a21714455c9cff1d3b1ff31c3c6228f6b2dc772087630bf9d3580d20b7f4e13c"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 23 and "arXiv:2610.00582v1" in pages[0]
        assert "Weihang Zhang2" in pages[0] and "2Institute of Media Technology and Experience Design, Huawei" in pages[0]
    t4 = pages[6].split("Table 4:",1)[1].split("Table 5:",1)[0]
    assert "chosen as the best one" in t4
    assert "select their top 1 to 3" in pages[7]
    assert "selected their top 1 to 3 choices" in pages[16]
    assert "chose the single best crop" in pages[16]
    data = t4.split("GAIC CACNet UNIC InstructCrop Venus CPIC (ours) ",1)[1]
    values = list(map(D,data.split()))
    assert len(values) == 6
    total = sum(values)
    low = total - len(values)*D("0.05")
    print("Table 4 (%):",data,"sum =",total,"rounding lower bound =",low)
    assert total == D("213.5") and low > 100

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R261000582.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
