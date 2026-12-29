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
    assert digest.hexdigest() == "f7529f5b65626be9e79188f4abc2a65e548dd0fef1c6dc574b72afcdf9034e72"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 18 and "arXiv:2612.40521v1" in pages[0]
    assert 'Huawei Turkiye R&D' in pages[0] and 'Huawei R&D' in pages[0]
    assert 'PREPRINT (V2.0)' in pages[12]
    assert '+4.1% to +6.0% win (n = 50/25; −5.1%–6.5% TPOT)' in pages[9]
    assert 'consistent +4.1%–+6.0% BF16 E2E wins across n = 50/25 benchmarks (Table 6)' in pages[11]
    p = pages[12]
    assert 'BF16 and post-dedup' in p and 'Qwen3.8-27B + MTP-5 (c = 1' in p
    assert 'BF16 MMMU (max_tok=1024, n = 49) 127.8 135.5 +6.0%' in p
    assert 'BF16 DocVQA (n = 50, 1.0 s TTFT) 60.6 59.8 −1.3% −2.0% (7.51 vs. 7.67 ms)' in p
    assert 'BF16 MathVista think=on (n = 25) 128.1 135.4 +5.7% −4.8%' in p
    assert 'BF16 MMMU think=off (n = 50) 110.9 116.1 +4.7% −8.2%' in p
    def change(a,b):
        return (D(b)/D(a)-1)*100
    delta = change('60.6','59.8')
    assert delta.quantize(D('0.1')) == D('-1.3') and change('60.55','59.85')<0
    assert change('127.8','135.5').quantize(D('0.1')) == D('6.0')
    print('DocVQA E2E change (%)',delta)
    print('DocVQA TPOT change from printed times (%)',change('7.67','7.51'))
    for a,b in [('7.27','6.92'),('8.31','7.63')]:
        assert not D('5.1') <= -change(a,b) <= D('6.5')
        print('TPOT reduction (%)',-change(a,b))

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R261240521.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
