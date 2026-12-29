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
    assert digest.hexdigest() == "b0a7d93410e2038a87ce42a2912191cbbe512253c206fb29c40e124d09cb4fe3"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 23 and "arXiv:2610.41822v1" in pages[0]
    assert 'Huawei Technologies Co. Ltd.' in pages[0]
    row = pages[8].split('Llama2-70B FP16',1)[1]
    assert 'QTIP 2.00 3.70 5.48 75.1 80.2 -' in row
    assert '69.5 / 71.2' in row
    for phrase in ['exclude HellaSwag', 'TVQ+QuIP# vs QuIP#', 'consistently outperforms', '0.9% on average']:
        assert phrase in pages[9]
    for model, expected in [('QuIP#', ('70.55','68.94')), ('TVQ+QuIP#', ('70.20','68.58'))]:
        cells = row.split(model+' 2.00 ',1)[1].split()
        v = list(map(D,cells[2:7]))
        means = [(sum(v)-v[2])/4, sum(v)/5]
        assert means == list(map(D,expected))
        assert [x.quantize(D('0.1'),rounding=ROUND_HALF_UP) for x in means] == [D(cells[9]),D(cells[7])]
        print(model, v, 'excluding / including HS', *means)
    assert D('70.55')-D('70.20')-2*D('0.05') == D('0.25')

    assert 'TVQ+QTIP 390 50 440' in pages[10] and 'within 100-400 total GPU-hours' in pages[10]
    assert 390+50==440>400
    assert '99.9 % 256 16 ×5.0' in pages[17]
    assert '99.99% of accuracy is five times faster' in pages[18]
    print('Table 2 vs text:',390+50,400,'Table 6 vs text:',99.9,99.99)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R261041822.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
