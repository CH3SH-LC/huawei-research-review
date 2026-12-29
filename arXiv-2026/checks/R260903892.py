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
    assert digest.hexdigest() == "62743fe29524cad58266236eacd1de47f7f7a1a2e3bdac03b39ef68905451930"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 14 and "arXiv:2609.03892v2" in pages[0]
    assert 'Riemann Lab, Huawei Technologies' in pages[0]
    table=pages[6].split('Table 5:')[0]
    assert 'Rank is each method’s overall standing by Avg.' in pages[6]
    assert '+18.8, +17.0, and +13.9' in pages[6]
    # Extract rank and the nine one-decimal entries per row as integers in tenths.
    parsed=re.findall(r'(?<!\S)(\d+) ((?:\d+\.\d ){8}\d+\.\d)(?=\s|$)',table)
    assert len(parsed)==25
    rows=[[int(z.replace('.','')) for z in scores.split()] for rank,scores in parsed]
    assert 'Qwen2.5-VL-7B 19 33.0' in table and 'Spatial-MLLM (Wu et al. 2025a) 4 48.4' in table
    assert 'GraFT (Qwen2.5-VL-3B, Ours) 5 47.5' in table
    assert 'GraFT (Qwen2.5-VL-7B, Ours) 3 50.0' in table
    assert [rows[i][0] for i in [10,16,22,23,24]]==[330,484,475,500,514]
    means=[sum(r[1:])/80 for r in rows]
    assert [i for i,r in enumerate(rows) if abs(sum(r[1:])-8*r[0])>8]==[10,16]
    assert rows[16][0]>rows[22][0] and means[16]<means[22]
    print('Equal means',[(i,means[i]) for i in [10,16,22,23]],'gain',means[23]-means[10])
    for idx,c in [(10,[57,25,14,12,-3,-29,-35,-39]),(16,[72,9,130,-57,58,-213,-22,-51])]:
        rr=[rows[i] for i in [idx,22,23,24,0,1,2,3]]
        combined=[sum(a*(r[0]-r[j]) for a,r in zip(c,rr)) for j in range(1,9)]
        bound=sum(map(abs,c))
        assert min(combined)>bound
        print('Column contrasts',combined,'minimum',min(combined),'limit',bound)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260903892.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
