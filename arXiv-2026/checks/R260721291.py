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
    assert digest.hexdigest() == "ff1f75ac60c0c600c3a8f193cb159242c43e6708648987b3eebcfb223b4ca291"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 12 and "arXiv:2607.21291v1" in pages[0]
    assert 'ACS Lab, Huawei Technologies Co., Ltd.' in pages[0]
    assert 'depth-sparse methods such as' in pages[1] and 'and DLO [22]' in pages[1]
    assert 'lowest PPL among sparse methods at every compression level' in pages[6]
    for pct, leader in [(90,'DLO'),(80,'AdaDSF (Ours)'),(70,'AdaDSF (Ours)')]:
        rows = pages[8].split(f'{pct}% ',1)[1].split('%')[0].split('Table 2:')[0]
        values = {m:(D(p),D(f)) for m,p,f in re.findall(r'(MoD|D-LLM|DLO|AdaDSF \(Ours\)) ([0-9.]+) ([0-9.]+)',rows)}
        assert len(values)==4 and min(values,key=lambda m:values[m][0])==leader
        if pct == 90:
            a,b = values['AdaDSF (Ours)'],values['DLO']
            assert a[0]-b[0]==D('0.2')>D('0.10') and a[1]<1<b[1]
        print(pct,leader,values)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260721291.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
