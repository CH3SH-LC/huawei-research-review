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
    assert digest.hexdigest() == "341cab240e19aa9934dc37c40219de110444a26a716c47fe4f2ec37570598e2f"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 20 and "arXiv:2610.17532v2" in pages[0]
        assert "Zhe Li3" in pages[0] and "3Institute of Media Technology and Experience Design, Huawei" in pages[0]
    t1, t2, scope, same, rule = (pages[i-1] for i in (7, 8, 18, 19, 20))
    assert "50 participants, each completing 10 comparison trials" in t1
    assert "500 comparison and 250 ablation trials in total" in t1
    assert "two anonymized outputs" in t1 and "component ablations are reported separately" in t1
    assert "wins plus half of the ties divided by the number of valid comparisons" in rule
    assert "Matched-data comparison No-Alignment Baseline Yes Yes Yes Yes Yes" in scope
    assert "FaceShot Yes Yes Yes Yes Yes FantasyPortrait Yes N/A Yes N/A N/A Wan-Animate-2 Yes Yes Yes Yes Yes" in scope
    assert "LivePortrait-Animal N/A Yes Yes Yes Partial" in scope
    # Each entry takes only ONE question per baseline and direction.
    # Columns within direction: Expression, Pose, ID, Overall (zero-based).
    rows = [
        ("Wan-Animate-2", 3, 0, 1),
        ("No-Alignment Baseline", 2, 1, 1),
        ("FaceShot", 0, 2, None),
        ("LivePortrait-Animal", 0, None, None),
        ("FantasyPortrait", 2, None, None),
    ]
    def minimum(rate):
        # y in tenths of a percent. k counts half-votes.
        # Accept both endpoints of |50*k/n - y/10| <= 0.05.
        y = int(D(rate)*10)
        for n in range(1,501):
            k = (y*n+250)//500
            if 0 <= k <= 2*n and 2*abs(500*k-y*n) <= n:
                return n
        raise ValueError(rate)
    lower = []
    for name, *cols in rows:
        a = t1.split(name+" ",1)[1].split()[4:8]
        b = t2.split(name+" ",1)[1].split()[1:9] if name in t2 else []
        for d, scores, col in zip(("H>A","A>H","cross A>A"),(a,b[:4],b[4:]),cols):
            if col is not None:
                rate = scores[col]
                lower.append(minimum(rate))
                print(name,d,("Expr.","Pose","ID","Overall")[col],rate,"n >=",lower[-1])
    assert lower == [43,112,49,37,49,35,31,8,26,31]
    ns = [int(same.split(name+" ",1)[1].split()[0]) for name in ("FaceShot","LivePortrait-Animal","Wan-Animate-2")]
    assert ns == [50]*3
    total = sum(lower)+sum(ns)
    print("Tables 1+2 >=",sum(lower),"; same species",sum(ns),"; combined >=",total,"vs 500")
    assert total == 571 > 50*10

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R261017532.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
