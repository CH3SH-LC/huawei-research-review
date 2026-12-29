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
    assert digest.hexdigest() == "d1c6a0b7b9ffe8d5f43fdb8452e0037f46aec481d52acf59bffd6fd1ab53dc13"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 28 and "arXiv:2509.22546v1" in pages[0]
    assert "500 seed instances" in pages[5] and "majority vote" in pages[5]
    assert "Easy (137), Medium (232), and Hard (131)" in pages[22]
    t = pages[25].split("CogFlow vs. Simulated-CogFlow ")[1]
    v = [D(q) for q in re.findall(r"\d+\.\d+",t)[:12]]
    print("Easy, Medium, Hard and overall", v)
    q = [int(10*x) for x in v[6:9]]
    # Nearest tenth of one percent, including both boundaries.
    def possible(n):
        limits = [((n*(2*a-1)+1999)//2000, n*(2*a+1)//2000) for a in q]
        return all(l<=u for l,u in limits) and sum(l for l,u in limits)<=n<=sum(u for l,u in limits)
    first = next(n for n in range(1,501) if possible(n))
    print("Smallest feasible denominator",first,"individual votes",possible(393))
    assert first==154 and not possible(393)
    avg = sum(n*p for n,p in zip([137,232,131],v[0:9:3]))/500
    print("Weighted wins and overall",avg,v[9])
    assert abs(avg-v[9])>D("0.10")

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R250922546.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
