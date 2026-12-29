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
    assert digest.hexdigest() == "9544cbc4be45d25c305c92788e962e65e8ab5d7281d721fcc6d40c3c50a40b52"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 13 and "arXiv:2601.04954v2" in pages[0]
    assert 'Huawei Technologies' in pages[0]
    for p in (6,12):
        assert '72.46 51.05 28.91 44.00 61.40 51.56' in pages[p]
    for a,b,c,u,v in [('72.46','87.25','15.8','14.8','IFEval'),('28.91','40.13','12.2','11.2','IFBench'),('51.56','64.79','13.4','13.2','Average')]:
        assert b+'↑'+c in pages[6] and b+'↑'+u in pages[12]
        delta=D(b)-D(a)
        assert abs(delta-D(c))>D('.06') and abs(delta-D(u))<D('.05')
        print(v,delta,'points',round(delta/D(a)*100,2),'percent')
    assert 'consistently outper' in pages[1] and 'performs on par with the Mix' in pages[1]
    diffs=[]
    for a,b in [('57.85','57.26'),('64.70','65.03'),('62.37','61.96'),('46.50','46.74')]:
        assert a in pages[2] and b in pages[2]
        diffs.append(D(a)-D(b))
    print('Hard-only minus Mix',*diffs)
    assert sum(x<0 for x in diffs)==2 and sum(diffs)>0

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260104954.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
