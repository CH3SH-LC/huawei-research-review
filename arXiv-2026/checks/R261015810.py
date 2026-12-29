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
    assert digest.hexdigest() == "7d3b8d2ff85855f8ca7194638e3fb4edf0fd5450b3d1bb5c5150f37ed0d77230"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 28 and "arXiv:2610.15810v1" in pages[0]
        assert "Boqiang Guo4" in pages[0] and "4 Huawei Technologies Co., Ltd" in pages[0]
        page=doc[7]
        assert "The best result is shown in bold, and the second-best result is underlined" in pages[7]
        assert "MME-Lite" in page.get_textbox(fitz.Rect(289,146,333,163))
        strokes=[item["rect"] for item in page.get_drawings()]
        cells=[]
        vision=[]
        for block in page.get_text("dict",flags=fitz.TEXTFLAGS_DICT & ~fitz.TEXT_PRESERVE_IMAGES)["blocks"]:
            for line in block["lines"]:
                for s in line["spans"]:
                    x,y=s["origin"]
                    if 387<x<397 and 174<y<387 and re.fullmatch(r"\d+\.\d",s["text"].strip()):
                        under=any(abs(r.x0-x)<1 and 10<r.width<19 and 0<r.y0-y<2.5 for r in strokes)
                        vision.append((D(s["text"]),s["font"].endswith("Medi"),under,y))
                    if not (302<x<310 and 174<y<387 and re.fullmatch(r"\d+\.\d",s["text"].strip())):
                        continue
                    under=any(abs(r.x0-x)<1 and 10<r.width<16 and 0<r.y0-y<2.5 for r in strokes)
                    cells.append((D(s["text"]),s["font"].endswith("Medi"),under,y))
        cells.sort(key=lambda t:t[-1])
        print("MME-Lite (score, bold, underline, baseline y):",cells)
        assert len(cells)==15,len(cells)
        for i,name in [(7,"Thyme-RL"),(8,"Monet"),(11,"GRPO"),(12,"GSPO")]:
            y=cells[i][3]
            assert name in page.get_textbox(fitz.Rect(104,y-7,228,y+1.8)),(name,y)
        assert "77.9" in pages[7]
        assert "MMMU-Pro-V" in pages[7]
        vision.sort(reverse=True)
        assert len(vision)==16 and vision[0][:3]==(D("38.5"),False,True)
        assert vision[1][0]==D("37.1") and not any(r[1] for r in vision)
        assert "PAPO-7B" in page.get_textbox(fitz.Rect(104,243,227,252))
        print("MMMU-Pro-V highest score is underlined:", vision[0])
    best=sorted(cells,reverse=True)[:4]
    assert [(x,b,u) for x,b,u,y in best]==[(D("55.5"),False,False),(D("55.2"),False,False),
        (D("54.2"),True,False),(D("53.8"),False,True)]
    assert sum(b for x,b,u,y in cells)==sum(u for x,b,u,y in cells)==1
    assert best[1][0]-best[2][0]-D(".1")==D(".9")
    assert (sum(map(D,"83.8 75.2 72.7 53.0 40.7 37.1 72.9 75.4".split()))/8).quantize(D(".1"),rounding=ROUND_HALF_UP)==D("63.9")
    assert "63.9" in pages[7]
    print("Marked scores rank third and fourth. The L2T-7B AVG remains 63.9.")

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R261015810.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
