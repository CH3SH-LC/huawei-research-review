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
    assert digest.hexdigest() == "8ac24988d0c71496bd2293bad002467021f743d3dc6c01994c42b92e01dd2c00"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==20 and 'Huawei' in pages[0]
    t = pages[14]
    assert 'with (R1) and without (R2) KAWHI' in t
    a,b = map(D,re.search(r'durations of ([\d.]+)s and ([\d.]+)s, respectively',t).groups())
    assert 'overhead of 19.6s' in t and b-a == D('19.6')
    print('Text and figure readings, %',100*(a-b)/b,100*(b-a)/a)
    # Read the raster VP count and Figure 7 legend visually in the supplied crops.
    assert 'AO - 88 (20.8%) CE - 74 (17.3%) RAE - 47 (11.0%) Others - 8 (1.9%)' in pages[1]
    assert '48.9% of failures' in pages[1]
    counts = [209,88,74,47,8]
    print(sum(counts),[round(100*x/sum(counts),1) for x in counts])
    assert sum(counts)==426 and round(100*counts[0]/sum(counts),1)==49.1

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E051.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
