"""I131. Check the published numbers, column layout and typeface on pp. 8, 19 and 22.
I131。核对 PDF 第 8、19、22 页的数字、列顺序和字体。只使用公开表格。
"""
from pathlib import Path
from decimal import Decimal as D
from collections import defaultdict
import re
import fitz

def check(pdf):
    with fitz.open(pdf) as doc:
        assert len(doc) == 22
        p = doc[18]
        text = ' '.join(p.get_text().split())
        assert 'Table 8:' in text and 'best result is highlighted in boldface' in text
        assert 'ViT-B/32 (%)' in text
        assert 'average AUROC of 0.934 on ImageNet-1K and 0.933 on ImageNet-R' in text
        rows = defaultdict(list)
        for block in p.get_text('dict', flags=0)['blocks']:
            for line in block.get('lines', []):
                for span in line['spans']:
                    t = span['text'].strip()
                    if re.fullmatch(r'0\.\d{3}', t):
                        left, y = span['origin']
                        rows[round(y, 1)].append((left,D(t),span['font']))
        assert len(rows) == 24
        grid = [sorted(rows[y]) for y in sorted(rows)]
        assert all(len(r)==12 for r in grid)
        allrows = sorted(rows)
        # 3 blocks, 7 data rows and 1 average each. AUROC and F1 alternate.
        # 三组数据，每组七行及一行平均值，两项指标交替排列。
        assert text.count('Average')==3 and text.index('ImageNet-Sketch')>text.index('ImageNet-R')
        assert all('BadNets' in p.get_text(clip=fitz.Rect(85, allrows[j]-7, 527, allrows[j]+1))
                   for j in [0,8,16])
        assert [m.group() for m in re.finditer(r'AUROC|F1-score', text[:text.index('ImageNet-1K')])] == ['AUROC','F1-score']*6
        assert 'SCALE-UP STRIP Description Font Language Subspace Detection' in text
        mismatches=[]
        for i, row in enumerate(grid):
            for m in [0,1]:
                entries=row[m::2]
                vals=[v for _,v,_ in entries]
                # The PDF uses a medium-weight face to distinguish one of six values.
                # 用该行实际字体区分标出的数值，另见原页截图。
                marked=[k for k,(_,_,font) in enumerate(entries) if font.endswith('-Medi')]
                assert len(marked)==1 and all(font.endswith(('-Medi','-Regu')) for _,_,font in entries)
                if vals[marked[0]] != max(vals):
                    mismatches.append((i,m,marked[0],vals.index(max(vals))))
        assert mismatches==[(16,1,5,2)],mismatches
        vals=[v for _,v,_ in grid[16][1::2]]
        assert vals==list(map(D, ['0.667','0.669','0.774','0.667','0.667','0.755']))
        gap=vals[2]-vals[5]
        assert gap==D('0.019') and gap-D('0.001')==D('0.018')
        print('Table 8 / 表 8',len(grid)*2,'comparisons / 组比较',len(mismatches),'marking discrepancy / 标注不符')
        print('F1',vals[2],'>',vals[5],'gap / 差值',gap,'rounding lower bound / 舍入后下界',gap-D('0.001'))
        print('Sketch F1 means / 该组平均值',grid[-1][5][1],grid[-1][11][1])
        assert grid[-1][5][1]==D('0.812') and grid[-1][11][1]==D('0.881')
        # Compare printed means to the full intervals allowed by three-place inputs.
        # 已显示的均值及分项都按三位小数考虑舍入区间。
        tested=0
        for pg,blocks,terms,cols in ((8,3,7,12),(19,3,7,12),(22,2,3,6)):
            cells=[D(t.strip()) for t in doc[pg-1].get_text().splitlines() if re.fullmatch(r'0\.\d{3}',t.strip())]
            count=blocks*(terms+1)*cols
            assert len(cells)>=count
            for i in range(blocks):
                base=i*(terms+1)*cols
                for col in range(cols):
                    mean=sum(cells[base+col+j*cols] for j in range(terms))/terms
                    printed=cells[base+col+terms*cols]
                    assert abs(mean-printed)<=D('.001')
                    tested+=1
        assert tested==84
        print('Means compatible with the rounding intervals / 均值与显示精度相容',tested)
if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'I131.pdf')
