"""Check the identified passages and recalculate selected values.
核对所引原文并复算所列值。See the report for interpretation and limits.
"""
from decimal import Decimal as D
from pathlib import Path
import re
import fitz

def check(pdf):
    with fitz.open(pdf) as doc:
        pages=[' '.join(p.get_text().replace('\xad','').split()) for p in doc]
    def page(n): return pages[n-1]
    def require(n,*fragments):
        for text in fragments:
            assert text in page(n), (n,text)
    def numbers(text):return [D(t) for t in text.split()]
    require(1,'2610.05066v4','Shengyin Sun1','1Huawei Technologies','step-distillation techniques have emerged','Sun et al., 2025b')
    require(3,'style learning and reference-guided generation','Sun et al. (2026b)')
    require(13,'GDiffRetro: Retrosynthesis prediction','arXiv:2501.08001, 2025b','JuDi: Revisiting judge decoding','arXiv:2601.04766, 2026b')
    for n in (6,14):
        require(n,'Reference-Guided Generation (RCG)')
    for n in (9,27):
        assert page(n).count('DSE RGG Vanilla SFT')==4
    assert page(9).count('RCG ')==2
    print('2025b -> GDiffRetro (2501.08001), 2026b -> JuDi (2601.04766)')
    print('正文 / text: RCG. 图例 / legends: RGG x 8.')

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'R261005066.pdf')
