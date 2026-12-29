"""Read the signed PDF, verify its version and check printed values locally.
用 PyMuPDF 核对会议 PDF 与原文定位。脚本只读 PDF，不调用任何模型。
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
    assert digest.hexdigest() == "fda9c2903766a396c0d98f96dbd70e133d799f6d954b302bf5b24ef1a51f65a8"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==20 and 'Huawei' in pages[0]
    assert 'Panoramic expansion alone already recovers most of this gap' in pages[12]
    a,b,c = [D(pages[13].split(label+' ')[1].split()[3]) for label in
             ('Planar with 4DGS','Pano without 4DGS refinement','PanoGaussian (Ours)')]
    print('uPSNR',a,b,c,100*(b-a)/(c-a),c-b)
    assert 100*(b-a+D('.01'))/(c-a-D('.01')) < 35
    assert '16.94 0.449 0.598 18.63 0.614 0.290 14.97 0.371 0.487' in pages[9]
    assert '14.06 0.351 0.428' in pages[9] and '10.88 0.315 0.441' in pages[9]
    for p,i in [(16,15),(17,37),(18,56),(19,70)]:
        s = pages[p-1]
        x,y = [s.split(str(k)+'. ',1)[1].split('. In:',1)[0] for k in (i,i+1)]
        print('Matching entries',i,i+1,x[:40])
        assert x == y

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E048.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
