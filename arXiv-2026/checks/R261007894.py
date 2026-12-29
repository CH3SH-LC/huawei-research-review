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
    assert digest.hexdigest() == "0c91d94ce0fe7c0e7ee58a4039edb5b772ef0bc8e9daa25025dda6b62b96fc30"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 22 and "arXiv:2610.07894v1" in pages[0]
    assert '2Huawei Noah’s Ark Lab' in pages[0]
    assert '35/39 demonstrate substantially higher OverAns than OverAbs' in pages[6]
    rows=[list(map(D,s.split())) for s in re.findall(r'(?:\b\d{1,3}\.\d{2}\b\s*){10}',pages[2])]
    assert len(rows)==39 and '3,344' in pages[15]
    diff=[r[8]-r[9] for r in rows]
    assert sum(x>0 for x in diff)==sum(x>5 for x in diff)==34
    assert min(x for x in diff if x>0)==D('8.69')
    neg=[r for r in rows if r[8]<r[9]]
    assert len(neg)==5 and 0 not in diff
    for r in neg:
        gap=sum((r[2*i]-r[2*i+1])*w for i,w in enumerate([1000,762,791,791]))/3344
        print('Avg.',*r[8:],'size-weighted gap',gap)
        assert gap<0
    assert 'Llama-3.1/3.1/3.3-Instruct' in pages[16]
    for size in [1,3]:
        assert f'Llama-3.2-{size}B-Instruct' in pages[2]

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R261007894.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
