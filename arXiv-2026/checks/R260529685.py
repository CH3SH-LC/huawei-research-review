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
    assert digest.hexdigest() == "def946faa9534a108594ec0fd3e156f8313170e37097a92feba12389ff705d5a"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 15 and "arXiv:2605.29685v1" in pages[0]
    from statistics import mean,stdev
    assert 'Human Machine Interaction Lab, Huawei Technologies' in pages[0]
    assert 'each model runs the full 137- item benchmark 3 times independently' in pages[5]
    assert 't(26.9) = 3.80' in pages[5]
    assert 'Human (n = 14) LLM (n = 5)' in pages[6] and 'LLM n = 15 models' in pages[6]
    assert 'All Average 0.704 0.032 [0.687, 0.719] 0.751 0.036' in pages[6]
    assert 5+14-2<26.9<=15+14-2
    def welch(m,s,n):
        u,v=s*s/n,.032**2/14
        return (m-.704)/(u+v)**.5,(u+v)**2/(u*u/(n-1)+v*v/13)
    scores=[.786,.725,.788,.747,.711]
    assert all(f'{z:.3f} [' in pages[6] for z in scores)
    print('Run df',welch(.751,.036,15)[1],'model t,df',welch(mean(scores),stdev(scores),5))
    assert '60 (model, item) cells, 78.3%' in pages[7] and 'Binomial null' in pages[7] and '94.49' in pages[7]
    # Figure 4D, manually transcribed from top to bottom. Columns = 0,1,2,3 correct.
    bars=[[3,5,1,3],[5,2,1,4],[6,1,2,3],[6,0,0,6],[7,1,0,4]]
    assert all(sum(row)==12 for row in bars)
    obs=list(map(sum,zip(*bars)))
    assert obs==[27,9,4,20] and round((obs[0]+obs[3])*100/60,1)==78.3
    chi=sum((o-e)**2/e for o,e in zip(obs,[7.5,22.5,22.5,7.5]))
    assert round(chi,2)==94.84
    print('Pearson chi-square at p=0.5',chi)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260529685.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
