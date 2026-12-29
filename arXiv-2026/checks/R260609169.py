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
    assert digest.hexdigest() == "2e5ce1a8b511726d29f27b975450ce0964937d313d7f5977f4e721766facf1c8"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 30 and "arXiv:2606.09169v1" in pages[0]
        assert "Yu-Jie Yuan4 Chunwei Wang4" in pages[0] and "4Huawei" in pages[0].replace(" ","")
        # Domain and task counts occupy different columns. Do not count a row twice.
        tasks=[]
        domains=[]
        for n in range(19,23):
            p=doc[n-1]
            for x,y,_,_,text,*rest in p.get_text("words"):
                if (n>19 or y>415) and re.fullmatch(r"\(\d+\)",text):
                    (domains if x<155 else tasks).append(int(text[1:-1]))
    assert "Each task sample" in pages[6]
    assert "requires the model to generate outputs in an interleaved text" in pages[6]
    assert "T represents text and I represents image" in pages[18]
    assert len(domains)==19 and len(tasks)==97 and sum(domains)==sum(tasks)==3113,(domains,tasks)
    items=[
        (19,"Plant Identification",22,"TTT","Tropisms"),
        (21,"Rotational Mechanism Edit",31,"II","Rotational Mechanism Generation"),
        (21,"Sliding Mechanism Edit",30,"II","Sliding Mechanism Generation"),
        (22,"Cloud Dynamics",30,"II","Cloud State Evolution"),
        (22,"Solar Lighting",30,"IIIII","Visibility Obscuration"),
    ]
    for n,name,count,seq,next_row in items:
        expected=f"{name} ({count}) {len(seq)} [{', '.join(seq)}] {next_row}"
        assert expected in pages[n-1],expected
        assert len(set(seq))==1
        print(n,name,count,seq)
    # Control: a task with an additional mixed-modality sequence is deliberately omitted.
    assert "Rain Gradient Visuals (30) 2 [I, I] 2 [T, I]" in pages[21]
    assert sum(i[2] for i in items)==143
    assert (D(12034)/3113).quantize(D(".01"))==D("3.87")
    print("Five task counts total 143. No claim about unavailable sample-level logs.")

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260609169.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
