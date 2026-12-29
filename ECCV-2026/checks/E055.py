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
    assert digest.hexdigest() == "1aec3d4f501ca5839a88c9fb62b984d5ce120d5538818d41a7c62605604a4ff9"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==19 and 'Huawei' in pages[0]
    t = pages[10]
    assert '80% and 58%' in pages[11] and '62% reduction in CD' in pages[11]
    def row(label,idx):
        return list(map(D,t.split(label)[idx].split()[:12]))
    b,m = row('BRepDiff [27]',1), row('DreamCAD (Ours)',2)
    n,z = row('NURBGen [54]',1), row('DreamCAD (Ours)',3)
    for x,y,want in [(b[2],m[2],80),(b[8],m[8],65),(n[2],z[2],60)]:
        print(x,y,100*(1-y/x))
        for e in (D('-.005'),D('.005')):
            assert round(100*(1-(y+e)/(x-e)))==want
    assert 'ABO [5]' in pages[2] and 'ABO [13]' in pages[8]
    assert 'Abo:' in pages[15].split('5. Collins')[1].split('6. ')[0]
    assert '3d-future:' in pages[15].split('13. Fu')[1].split('14. ')[0]

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E055.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
