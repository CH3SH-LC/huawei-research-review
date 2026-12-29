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
    assert digest.hexdigest() == "62879188a3bf0ebdc677c9f0fee31994914bd955d78a6de99c9c02ab06f52d36"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==19 and 'Huawei' in pages[0]
    t = pages[8]
    assert 'CamCloneMaster [24] Video' in t and 'CamCloneMaster [15] Video' in t
    assert 'ReCamMaster [15] Pose' in t
    s = pages[15]
    assert 'Recammaster:' in s.split('15. Jianhong Bai')[1].split('16. ')[0]
    assert 'Camclonemaster:' in s.split('24. Yawen Luo')[1]
    print('ReCamMaster [15], CamCloneMaster [24]')

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E053.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
