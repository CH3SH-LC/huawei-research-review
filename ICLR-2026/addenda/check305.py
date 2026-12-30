"""Recompute 34 printed deltas in Tables 1, 2 and 8. / 复算表 1、2、8 的 34 个增幅。"""
from pathlib import Path
from decimal import Decimal as D
import csv
import io
import re
import sys
import fitz
from pascal305 import check as check_pascal

if not __debug__:
    raise RuntimeError('Run without -O / 请勿关闭断言')
here = Path(__file__).resolve().parent
pdf = here.parent / 'papers' / '305.pdf'
check_pascal(pdf)  # Includes the official PDF SHA-256 check.
eps = D('0.005')
methods = ['FedMuscle', 'SAGE', 'FedHeNN', 'CoFED', 'FedDF', 'FedRCL', 'SimCLR', 'Pseudo-labeling']
settings = [f'R={r} T={t}' for r in (1, 10, 25) for t in (1, 3, 5)]
groups = {
    8: [('1 Pascal VOC', 6, methods), ('1 COCO', 6, methods),
        ('1 CIFAR-100', 6, methods), ('2 Setup2', 10, ['FedMuscle'])],
    26: [('8 COCO', 6, settings)]
}
# PDF coordinates in points. / 原文页码及矩形坐标，单位为点。
views = {7: (85, 467, 533, 584), 8: (90, 75, 525, 277), 26: (93, 229, 522, 361)}
results = []
exceptions = []
def delta(scores, base, dx=D(0)):
    assert len(scores) == len(base) and min(base) > eps
    return sum(100 * ((x + dx) / (y - dx) - 1) for x, y in zip(scores, base)) / len(scores)

def check_view(page, box):
    # Extract only the relevant part of the official PDF.
    image = page.get_pixmap(matrix=fitz.Matrix(3, 3), clip=fitz.Rect(*box), alpha=False)
    target = here / f'p{page.number + 1}.png'
    if '--images' in sys.argv:
        assert fitz.Pixmap(str(target)).samples == image.samples, target

with fitz.open(pdf) as doc:
    for page, box in views.items():
        check_view(doc[page - 1], box)
    for page, blocks in groups.items():
        text = ' '.join(doc[page - 1].get_text().replace('\xad', '').split())
        parts = text.split('∆(%) ↑ ')
        assert len(parts) == len(blocks) + 1
        for i, (label, n, names) in enumerate(blocks):
            width = len(names) + 1
            printed = parts[i + 1].split()[:width]
            assert D(printed[-1]) == 0
            values = [D(v) for v in re.findall(r'(\d+\.\d+)±', parts[i])]
            assert len(values) == n * width
            base = values[width - 1::width]
            for col, method in enumerate(names):
                scores = values[col::width]
                raw = printed[col]
                reported = D(raw)
                half = D(5).scaleb(reported.as_tuple().exponent - 1)
                value = delta(scores, base)
                lo, hi = delta(scores, base, -eps), delta(scores, base, eps)
                incompatible = hi < reported - half or lo > reported + half
                if incompatible:
                    exceptions.append((label, method))
                    print(label, method, reported, '=>', round(value, 6), round(lo, 6), round(hi, 6))
                results.append([page, label, method, n, ' '.join(map(str, scores)),
                                ' '.join(map(str, base)), str(reported), format(half, 'f'),
                                *[f'{v:.8f}' for v in (value, lo, hi)],
                                'Disjoint / 不相交' if incompatible else 'Overlap / 相交'])
            if page == 26:
                # Sensitivity test on copies of two columns. The PDF is never changed.
                a, b = values[2::width], values[5::width]
                assert (a[0], b[0], base[0]) == (D('48.90'), D('44.20'), D('42.17'))
                a[0], b[0] = b[0], a[0]
                x, y = delta(a, base), delta(b, base)
                print('Hypothetical swap / 假设互换', x, y)
                assert abs(x - D(printed[2])) <= eps and abs(y - D(printed[5])) <= D('0.05')

assert len(results) == 34 and exceptions == [
    ('1 Pascal VOC', 'FedHeNN'), ('1 COCO', 'FedHeNN'), ('2 Setup2', 'FedMuscle'),
    ('8 COCO', 'R=1 T=5'), ('8 COCO', 'R=10 T=5')]
buf = io.StringIO(newline='')
writer = csv.writer(buf)
writer.writerow(['页 / Page', '表及分组 / Table and block', '方法 / Method', '人数 / Users',
                 '分项 / Scores', '本地训练 / Local scores', '表列 / Printed (%)',
                 '显示值半单位 / Half unit (pp)', '复算 / Computed (%)',
                 '下界 / Lower (%)', '上界 / Upper (%)', '区间 / Intervals'])
writer.writerows(results)
data = buf.getvalue().encode('utf-8-sig')
worksheet = here / 'deltas305.csv'
assert worksheet.read_bytes() == data
print('34 comparisons, 5 disjoint intervals / 34 项中 5 项区间不相交')
