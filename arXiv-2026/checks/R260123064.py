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
    assert digest.hexdigest() == "3551a01383a18ec9c38360ff14e23effbdc276e3508a4831aeba8efa77a219a2"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 22 and "arXiv:2601.23064v2" in pages[0]
    assert 'Huawei Riemann Lab' in pages[0]
    assert '23–45%' in pages[14] and '(Euclidean) 47.3' in pages[15] and '(Hyperbolic) 21.4' in pages[15]
    assert 100*(1-D('21.45')/D('47.25'))>54
    print('IM2GPS reduction (%)',100*(1-D('21.4')/D('47.3')))
    assert '72.7 km' in pages[6] and all('73.4 11.3 43.8' in pages[n] for n in (7,15))
    assert 'Mean Distance (km)' in pages[7] and pages[7].count('Median distance error')>=2
    assert '77.0 46.3' in pages[6] and '82.9 55.0' in pages[6] and '+8.8%' in pages[1] and '+20.1%' in pages[1]
    for h,b,claim in [('82.9','77.0','8.8'),('55.0','46.3','20.1')]:
        print('relative gain (%)',100*(D(h)/D(b)-1))
        assert 100*((D(h)+D('.05'))/(D(b)-D('.05'))-1)<D(claim)-D('.05')
    import math
    assert all('dH(x, y) = arcosh' in pages[n] for n in (2,13)) and 'dH(x, y)/R' in pages[18]
    print('Distance from the two conventions',math.acosh(math.cosh(1)),2*math.acosh(math.cosh(1)))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260123064.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
