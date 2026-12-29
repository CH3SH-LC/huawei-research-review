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
    assert digest.hexdigest() == "9a0614e1829b663365b7a142c8dabf31fc01ac0bedc467e43d21e461e5c856ec"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 5 and "arXiv:2601.16618v1" in pages[0]
    assert 'Huawei Artificial Intelligence Laboratory' in pages[0]
    for s in ('28.27 22.82','14.65 13.99','14.14 16.46','24.20 20.79','17.11 17.20','25.04 21.59','25.12 21.78'): assert s in pages[2]
    for s in ('from 0.84','from 0.86','14.38 to 3.15','8.83 to 1.04'): assert s in pages[3]
    for a,b,r in [('17.20','16.46','0.86'),('21.59','20.79','0.84'),('28.27','14.65','14.38')]:
        assert abs(D(a)-D(b)-D(r))>D('.015')
        print(a,b,'difference',D(a)-D(b),'reported',r)
    assert D('28.27')-D('25.12')==D('3.15')
    assert D('22.82')-D('13.99')==D('8.83')
    assert D('22.82')-D('21.78')==D('1.04')

    # Check the font at the exact column position in this version.
    assert 'Bold marks the best' in pages[2]
    with fitz.open(pdf) as doc:
        spans = [s for b in doc[2].get_text('dict')['blocks'] if 'lines' in b
                 for line in b['lines'] for s in line['spans']
                 if abs(s['bbox'][0]-392)<2 and 211<s['bbox'][1]<277]
        cells = [(s['text'],s['font']) for s in sorted(spans,key=lambda z:z['bbox'][1])]
        print('CVSS-T, S2T fra2en, after DPO',cells)
        assert [s for s,f in cells] == ['20.94','20.61','20.86','20.75']
        assert cells[-1][1].endswith('-Medi') and all(f.endswith('-Regu') for s,f in cells[:-1])
        assert D(cells[-1][0]) < D(cells[-2][0]) < D(cells[0][0])
    assert '[18] Sergey Edunov, “Understanding back-translation at scale,” arXiv preprint arXiv:1808.09381, 2018. [19]' in pages[4]
    print('Compare [18] by hand with the four authors at https://arxiv.org/abs/1808.09381')
    assert 'Translatron2 [9]' in pages[0]
    assert 'Translatotron 2: High-quality direct speech' in pages[4].split('[9]')[1]

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260116618.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
