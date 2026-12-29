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
    assert digest.hexdigest() == "b4bc401b9524a124ce853f5ba070255f3da8202f8b92d754d8a89a2bb7a31a26"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 36 and "arXiv:2602.11164v1" in pages[0]
    assert "Huawei" in pages[0]
    t = pages[8]
    assert "Macro AVG" in t
    def row(name):
        values = [D(x.rstrip("%")) for x in t.split("Macro AVG",1)[1].split(name+" ")[1].split()[:7]]
        mean = sum(values[:6])/6
        eps = D("0.05")
        print(name,values,"mean range",mean-eps,mean+eps,"printed range",values[-1]-eps,values[-1]+eps)
        return mean,values[-1]
    r,l,m = map(row,("Deepseek-R1*","LLMOPT-Qwen2.5-14B*","MIND-Qwen2.5-7B"))
    assert min(abs(a-b) for a,b in (r,l))>D("0.10")
    assert r[1]<m[1] and r[0]>m[0]+D("0.10")
    print("MIND-Qwen2.5-7B minus DeepSeek-R1",m[1]-r[1],m[0]-r[0])

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260211164.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
