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
    assert digest.hexdigest() == "738f49564640b55d3241a85ca8cef70f5ef39058f496bbfa9c6c400a8a1d6b3b"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==17 and 'Huawei' in pages[0]
    t = pages[10]
    assert 'significantly outperforms all baselines in PSNR, SSIM, and LPIPS' in t
    a,b = [list(map(D,t.split(k)[1].split()[:6])) for k in ('USPLAT4D [8]','PASTEL (Ours)')]
    assert b[0]>a[0] and b[2]<a[2]
    assert b[1]-a[1]==D('-.001') and b[4]-a[4]==D('.023')
    print('SSIM and mSSIM differences',b[1]-a[1],b[4]-a[4])

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E059.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
