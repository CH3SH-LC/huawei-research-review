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
    assert digest.hexdigest() == "9552246d752f768e8dc9db06f49462ac7c99c5346e26927a04cf14d8efe1567c"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==17 and 'Huawei' in pages[0]
    assert 'GEN3C [13]' in pages[2] and 'Waymo Open Dataset (WOD) [25] and PandaSet [29]' in pages[8]
    for page,number,stop,terms in [(16,13,14,['Liu, X.','GEN3C: Generalizable','(NeurIPS) (2024)']),(17,25,26,['Vasudevan, V., Wang, W., Anguelov, D.', 'Waymo Open Dataset']),(17,29,30,['Xiao, J., Owens, A., Torralba, A.: PandaSet','(ICCV) (2021)'])]:
        item=pages[page-1].split(str(number)+'. ',1)[1].split(str(stop)+'. ',1)[0]
        assert all(x in item for x in terms)
        print(number,item)
    print('Compare bylines and venues manually with the linked publisher records.')

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E080.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
