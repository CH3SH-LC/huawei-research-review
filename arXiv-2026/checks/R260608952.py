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
    assert digest.hexdigest() == "d1899586112decfad404eb3327cf7e8ec279d8cd8dd9c228e5d4303f38ec1cc1"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 30 and "arXiv:2606.08952v1" in pages[0]
    assert 'Huawei Noah’s Ark Lab' in pages[0] and '1,050 questions' in pages[6]
    assert 'Table 3: Evaluation on the MindCube (tiny split)' in pages[7]
    assert 'Think3D-4B† [46] 44.0 42.5 37.5 42.5' in pages[7]
    assert 'AlloSpatial-4B (Ours) 69.1' in pages[7] and '2601.13029' in pages[12]
    # Source: Think3D arXiv:2601.13029v3, pp. 9 and 11.
    if __name__=='__main__':
        src=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parents[1]/'sources/R260608952/2601.13029v3.pdf'
        with src.open('rb') as f:
            assert hashlib.file_digest(f,'sha256').hexdigest()=='b7a4e83a9310fe93fcfaaeab6591f66c3496a48bebd484c7ec16848d5630d975'
        with fitz.open(src) as doc:
            assert '40 questions from each category' in ' '.join(doc[8].get_text().split())
            s=' '.join(doc[10].get_text().split())
            assert 'BLINK (MV) MC (Rotation) MC (Among) MC (Around) Avg' in s
            assert '53.39 (+7.28) 42.50 (+11.67) 37.47 (+11.64) 42.50 (+6.67) 43.97' in s
    mc=list(map(D,('42.50','37.47','42.50')))
    mixed=(sum(mc)+D('53.39'))/4
    assert [v.quantize(D('.1'),rounding=ROUND_HALF_UP) for v in [mixed,*mc]]==list(map(D,('44.0','42.5','37.5','42.5')))
    assert D('44.0')-D('.05')>max(mc)+D('.05')
    print('MindCube subset mean, with BLINK, printed difference',sum(mc)/3,mixed,D('69.1')-D('44.0'))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260608952.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
