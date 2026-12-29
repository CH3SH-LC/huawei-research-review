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
    assert digest.hexdigest() == "c9650e9f3da4d9df63a4dcd973e3a3570edd0efdf4b88bf4d944f3429b5c9d90"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 10 and "arXiv:2608.07581v1" in pages[0]
    assert 'Yang Qin† Huawei Technologies Ltd.' in pages[0]
    s = pages[4].replace('- ', '')
    assert 'across all reported metrics on both datasets' in s
    assert '2.89% over GRPO and 1.63% over GSPO' in s
    def read(table, scale, method, col):
        block = pages[5].split(f'Table {table}:',1)[1].split(f'Qwen-{scale}B ',1)[1]
        row = block.split('+ '+method+' ',1)[1]
        return D(row.split()[col].split('(')[0])
    diffs = [read(2,7,'Ours',1)-read(2,7,'GSPO',1),read(3,3,'Ours',2)-read(3,3,'DAPO',2)]
    assert diffs == [D('-0.10'), D('-0.11')] and max(diffs)+D('0.01') < 0
    ours, gspo, grpo = [read(2,3,m,1) for m in ['Ours','GSPO','GRPO']]
    delta = ours - gspo
    assert delta == D('1.67') and ours-grpo == D('2.89')
    assert min(delta-D('0.01'),100*(delta-D('0.01'))/(gspo+D('0.005'))) > D('1.635')
    print('MBPO minus competitors', *diffs, 'gain in points', delta, 'relative %', 100*delta/gspo)

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260807581.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
