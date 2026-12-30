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
    assert digest.hexdigest() == "5ecde3fa381c80fd3de1d41124895aa7c4e4e1991cb1f6bd548eba854a3923c4"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 19 and "arXiv:2602.21956v2" in pages[0]
    assert '1,450 image-text pairs' in pages[8] and 'following the same evaluation procedures' in pages[9]
    def comet(label):
        row=pages[9].split(label+' (Qwen3-VL 8B) 8B ')[1]
        return list(map(D,re.findall(r'/ (\d+\.\d)',row)[:9]))
    a,b=comet('GLoTran'),comet('GLoTran-LoRA')
    diff=[x-y for x,y in zip(a,b)]
    assert len(diff)==9 and min(diff)>0
    # Reference [66], Table 3. Put Cover before Leaflet to follow Table 2.
    counts=[200,200,200,200,200,190,100,160]
    assert sum(counts)==1450
    print('COMET gaps',diff,'weighted',sum(n*x for n,x in zip(counts,diff))/sum(counts))
    # Any nonnegative weights totaling one preserve the upper bound.
    assert max(diff[:8])+D('.1')==D('2.2') < diff[8]-D('.1')==D('3.5')
    s = pages[12]
    assert 'Huawei Translation Services Center' in pages[0] and '141.0%' in s
    data = s.split('Introduction Leaflet ')[1]
    vals = [D(u) for u in re.findall(r'\b\d+\.\d{2}\b',data)[:144]]
    assert len(vals) == 144
    eps = D('.005')
    for j in [0,48,96]:
        pairs = list(zip(vals[j:j+16],vals[j+16:j+32]))
        gain = [100*(b-a)/a for a,b in pairs]
        upper = max(100*(b-a+2*eps)/(a-eps) for a,b in pairs)
        print('BLEU max, COMET max, upper',max(gain[::2]),max(gain[1::2]),upper)
        assert min(gain)>0 and upper < 133
        if j == 48:
            assert pairs[8] == (D('27.43'),D('44.59')) and max(gain)==gain[8]


if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260221956.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
