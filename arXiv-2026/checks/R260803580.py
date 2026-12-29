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
    assert digest.hexdigest() == "8938278df8edda5cab578987839cb209234f596f2c06839226e98fa71b28acec"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 20 and "arXiv:2608.03580v1" in pages[0]
        assert "Yaozhi Wen1" in pages[0] and "1Huawei Technologies" in pages[0]
    t = pages[5]
    assert "mean relative performance across datasets, normalized by the corresponding vanilla model performance" in t
    segment = t.split("LLaVA-Next-7B 0% Vanilla ",1)[1]
    vanilla = list(map(D,segment.split()[:9]))
    rows = segment.split("40% Wanda-sp ",1)[1]
    eps = D("0.005")
    for model, line, expected in [("Wanda-sp",rows,"55.23"),("FLAP",rows.split("FLAP ",1)[1],"61.51"),("SlimVLM",rows.split("SlimVLM ",1)[1],"74.59")]:
        data = list(map(D,line.split()[:10]))
        assert len(data) == 10 and data[9] == D(expected)
        def score(delta):
            return sum((a+delta)/(b-delta) for a,b in zip(data[:9],vanilla))*100/9
        lo,nominal,hi = score(-eps), score(D(0)), score(eps)
        print(model,"printed",expected,"computed",nominal,"range",lo,hi)
        if model == "Wanda-sp":
            assert hi < data[9]-eps and nominal.quantize(D(".01")) == D("46.66")
        else:
            assert lo <= data[9]+eps and hi >= data[9]-eps

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260803580.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
