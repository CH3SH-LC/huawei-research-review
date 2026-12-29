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
    assert digest.hexdigest() == "8488dc28731430d964f5b839fc43b3c88bcada250d57bc936eb75deac8491883"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==19 and 'Huawei' in pages[0]
    assert "evaluation server" in pages[8]
    t = pages[10]
    assert "AP50 PL BD BR GTF SV LV SH TC BC ST SBF RA HA SP HC" in t
    assert "RiO-DETR-m HGNet-B2 18.6M 158G 8.8 80.9" in t
    for start in ("LSKNet-S [25] LSKNet-S 31.0M 161G 203.5", "YOLO26m-obb [37] YOLO26m 21.2M 183G 10.2"):
        reported, *classes = map(D, t.split(start)[1].split()[:16])
        assert len(classes) == 15
        mean = sum(classes)/15
        print(start, reported, classes, mean, "gap", mean-reported)
        assert abs(mean-reported) > D("0.10")
    print("RiO-DETR-m vs YOLO26m-obb", D("80.9")-reported, D("80.9")-mean)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E002.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
