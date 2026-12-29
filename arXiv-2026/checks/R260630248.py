"""Verify printed table order and accuracy differences. 仅核对原稿表格和正文。"""
from pathlib import Path
from decimal import Decimal as D
import hashlib
import sys
import fitz


def check(pdf):
    digest = hashlib.sha256()
    with Path(pdf).open('rb') as f:
        for block in iter(lambda: f.read(262144),b''):
            digest.update(block)
    assert digest.hexdigest() == 'ad5e3b3ecbfdcfa2467bb0e74103442f89bd3630ab3146cbb5c581961da4beb4'
    with fitz.open(pdf) as doc:
        assert len(doc)==18
        pages=[' '.join(page.get_text().split()) for page in doc]
        assert '1 Huawei Central Research Institute' in pages[0]
        assert 'arXiv:2606.30248v2' in pages[0]
        assert 'LCC 200 92.7 Recon Only 200 83.2 Shell-LCC 200 91.4 5 Experiments' in pages[8]
        assert 'standard reconstruction loss' in pages[9] and 'bottom row of Table 1' in pages[9]
        assert '−9.5%' in pages[9]
        rects=[doc[8].search_for(x)[0] for x in ('92.7','83.2','91.4')]
        assert rects[0].y0 < rects[1].y0 < rects[2].y0
        assert max(r.x0 for r in rects)-min(r.x0 for r in rects)<3
    for item in ('83.2','91.4'):
        print('92.7 minus',item,'=',D('92.7')-D(item),'percentage points')


if __name__ == '__main__':
    pdf=Path(__file__).resolve().parents[1]/'papers'/'R260630248.pdf'
    check(Path(sys.argv[1]) if len(sys.argv)>1 else pdf)
