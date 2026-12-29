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
    assert digest.hexdigest() == "7536e674e202dd973483f4774e87da5d52df34d7357bea026bb9c502c60c520a"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 24 and "arXiv:2612.39032v1" in pages[0]
        assert "Dezhi Peng2, Minghui Liao2" in pages[0] and "2Huawei Technologies Co., Ltd." in pages[0]
        # x=110..117 pt, bottom-to-top label on the left side of Fig. 5.
        label = " ".join(w[4] for w in doc[7].get_text("words")
                         if 110 <= w[0] and w[2] <= 117 and 198 <= w[1] and w[3] <= 261)
        assert " ".join(label.split()) == "OLHWD 2.0-2.2 Benchmark", label
    t = pages[7].replace("- ", "-")
    assert "OLHWDB-2.0-2.2 benchmark" in t.split("End-to-End")[0]
    assert "OLHWDB-2.0-2.2 and ICDAR-2013" in t.split("Figure 5:")[1]
    assert "OLHWDB-2.0-2.2" in pages[6]
    assert "OLHWD" + "B" == "OLHWDB"
    print("Fig. 5 / caption:",label,"/ OLHWDB-2.0-2.2")

    def row(n, values):
        assert values in pages[n-1], (n,values)
        return [D(v) for v in values.split()]

    old = row(8,"91.95 92.61 8.18 0.67 18.21")
    diff = row(8,"93.75 94.14 5.42 0.43 32.74")
    ours = row(8,"95.78 96.02 2.30 0.29 49.05")
    gains = [ours[j]-base[j] for base in (diff,old) for j in (0,1)]
    assert gains == list(map(D,"2.03 1.88 3.83 3.41".split()))
    assert "2.03/1.88" in t and "3.83/3.41" in t
    assert "28 participants provide 840 valid votes" in pages[16]
    assert "30 groups" in pages[16] and 28*30 == 840
    # All integral counts compatible with each reported percentage.
    counts = [[v for v in range(841) if (D(100*v)/840).quantize(D(".01"),rounding=ROUND_HALF_UP) == r[4]]
              for r in (old,diff,ours)]
    assert counts == [[153],[275],[412]] and sum(a[0] for a in counts) == 840
    diff2 = row(9,"93.79 94.09 4.64 0.34")
    ours2 = row(9,"94.76 95.05 3.50 0.28")
    delta = [(a-b)*s for a,b,s in zip(ours2,diff2,(1,1,-1,-1))]
    assert delta == list(map(D,"0.97 0.96 1.14 0.06".split()))
    assert pages[8].count("94.76 95.05 3.50 0.28") >= 3
    assert pages[8].count("95.78 96.02 2.30 0.29") >= 2
    for data in ("94.76 95.05 3.50 0.28","95.78 96.02 2.30 0.29"):
        assert data in pages[9]
    english = row(10,"7.98 24.48 11.41 0.51")
    for other in ("8.94 29.68 15.18 0.63","8.13 25.96 12.48 0.52"):
        assert all(a < b for a,b in zip(english,row(10,other)))
    print("Tables 1, 2, 6 consistent. Compatible votes:", counts)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R261239032.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
