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
    assert digest.hexdigest() == "6be2199d92b522f10c22034d8bb002ea718279d2c7953e713d0703b683bcbfd7"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages)==19 and 'Huawei' in pages[0]
    assert 'with SFT on' in pages[6] and 'with GRPO on' in pages[6]
    assert 'In the t-th iteration, we perform SFT followed by GRPO' in pages[8]
    assert 'the resulting model underperforms compared to when the training is warm-started' in pages[11]
    main = pages[9].split('Qwen2-VL-7B [42]')[1].split('4 Experiment')[0]
    high = [D(v) for v in re.findall(r'SyncLoop-(?:2nd|3rd) \d\.\dk \d+\.\d (\d+\.\d)',main)]
    rows = pages[11].split('Iteration Model SFT GRPO Geo-Sub-Aux ')[1:3]
    warm, initial = [[D(n) for n in re.findall(r'✔ (\d+\.\d)',r.split('Table ')[0])] for r in rows]
    for j in (0,2):
        assert warm[j+1] == high[j//2]
        print('Round',2+j//2,'initial minus warm (with / without SFT)',initial[j]-warm[j],initial[j]-warm[j+1])
        print('main minus warm with SFT',warm[j+1]-warm[j])
    assert initial[0] > max(warm[:2]) and warm[2] < initial[2] < warm[3]
    assert 'Table 7: Comparison of error-rates based on the second iteration. Methods Data Amount MMMU MME-sum' in pages[12]

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "E050.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
