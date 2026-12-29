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
    assert digest.hexdigest() == "4d1dd8d63242669c3830280e0202bec956b8e10eebcee0fb5be4e29bd0b4d059"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 27 and "arXiv:2605.24674v1" in pages[0]
    assert 'Huawei Inc.' in pages[0]
    assert 'routing split is Ls=17' in pages[6] and 'set to Ls=17' in pages[14]
    assert 'Ls=17 (ours) 77.42' in pages[7] and 'Ls=25 69.83' in pages[7]
    assert 'Ls=15 fixed' in pages[7]
    assert 'per-axis expansion of Table 2' in pages[19]
    assert 'Ls=15 (full, λ=0.75) 77.42' in pages[19] and 'Ls=22 69.86' in pages[19]
    assert 'averaged across the two MLLM judges' in pages[6]
    assert 'within each judge we report' in pages[23]
    assert 'RVEDiT is strongest' in pages[6]
    def rows(model):
        return [list(map(D,x.split()[:13])) for x in pages[6].split(model+' 5B 1280×704 ')[1:]]
    ours,other=rows('RVEDiT (Ours)'),rows('Kiwi-Edit [27]')
    assert len(ours)==len(other)==2
    for a,b in zip(ours,other):
        assert abs(a[0]-sum(a[1:])/12)<=D('.005')
        assert sum(b[1:4])/3>sum(a[1:4])/3+1
        print('Overall, Local Change RVEDiT / Kiwi',sum(a[1:])/12,sum(a[1:4])/3,sum(b[1:4])/3)
    print('Two judges',sum(sum(a[1:])for a in ours)/24)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260524674.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
