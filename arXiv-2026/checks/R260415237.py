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
    assert digest.hexdigest() == "1a2eb090877128f44d1b28d3a9b106e1397e974f0a51f9a7cc903bd7648e4dc4"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 15 and "arXiv:2604.15237v2" in pages[0]
        assert "Xuanfu Li6, Jin Ma6" in pages[0] and "6Huawei" in pages[0]
    assert "Evict3R† (budget-matched)" in pages[6]
    assert "0.6074 mean Accuracy, outperforming all baselines including OVGGT200" in pages[8]
    indoor, outdoor = pages[7].split("Table 3 Quantitative comparison on ETH3D",1)
    assert "Acc ↓ Comp ↓ NC ↑" in outdoor and "Acc ↓ Comp ↓ NC ↑" in indoor
    def first(text, key):
        return D(text.rsplit(key+" ",1)[1].split()[0])
    target = first(outdoor,"Ours200")
    for name in ("TTT3R [37]", "StreamVGGT [6]", "Evict3R† [46]", "InfiniteVGGT [47]"):
        value = first(outdoor,name)
        print("Mean Acc (lower is better):",name,value,"< Ours200",target)
        assert value+D(".0001") < target
    assert target < first(outdoor,"OVGGT200 [5]")
    def nc(name):
        values = indoor.split(name+" 300 ",1)[1].split()
        return list(map(D,values[4:6]))
    values = [nc(name) for name in ("InfiniteVGGT [47]","OVGGT [5]","Ours")]
    print("Table 2 NC (higher is better): InfiniteVGGT, OVGGT, Ours",values)
    for a,b,c in zip(*values):
        assert a>b>c
    print("Inspect Table 2 visually for bold and underline styling.")

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260415237.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
