"""WACV 2026. Recalculate from printed table values and an illustrative example.
用表中显示值和一个构造例复核，无须安装第三方库。"""
import sys
from decimal import Decimal as D
from fractions import Fraction as F

def rows(s):
    return [list(map(D,x.split())) for x in s.strip().splitlines()]

def W013():
    # Table 1. Each block follows the original row order, Ours last.
    # PSNR (higher), Delta E, Delta H and LPIPS (lower).
    a=rows("""
17.90 11.76 3.50 0.32
16.31 12.50 4.86 0.36
16.58 14.07 5.27 0.41
19.03 12.33 4.66 0.60
17.44 13.73 5.05 0.57
18.73 14.34 4.87 0.22
23.74 7.63 1.09 0.18
16.57 14.91 6.40 0.40
16.32 12.51 4.86 0.36
16.58 14.07 5.27 0.41
14.83 17.72 4.08 0.58
15.76 15.19 4.44 0.63
18.05 12.81 3.71 0.31
18.67 10.86 1.63 0.32
17.56 13.53 4.82 0.34
19.71 11.67 3.36 0.29
17.33 13.99 4.54 0.37
16.61 14.42 5.78 0.62
17.16 13.91 5.04 0.57
18.22 12.65 3.07 0.19
22.27 7.78 1.24 0.13
""")
    wins=[]
    for i,phone in enumerate(('Sony','iPhone','Blackberry')):
        tab=a[7*i:7*i+7]
        win=[all(sign*col[-1]>sign*v for v in col[:-1]) for sign,col in zip((1,-1,-1,-1),zip(*tab))]
        wins.append(sum(win))
        print(phone,win)
    assert wins==[4,3,4] and a[13][-1]-a[12][-1]==D('0.01')
    print('Ours',sum(wins),'/ 12. Figure 6 labels require visual inspection.')

def W014():
    # Example with two positive distances, no experimental inputs.
    d=[F(1),F(3)]
    p=[F(9,10),F(1,10)]
    def estimate(x):
        weights=[v/sum(x) for v in x]
        assert sum(weights)==1
        value=sum(a*b for a,b in zip(p,weights))
        print('weights',*weights,'probability',value)
        return value
    eq=estimate(d)
    prose=estimate([1/v for v in d])
    assert (eq,prose)==(F(3,10),F(7,10))

def W016():
    # Table 2, rows in print order. Each row ends in the printed PSNR average.
    groups=[
        rows("""
31.1653 31.3816 31.1068 31.2179
30.9331 31.2521 31.0966 31.0939
31.2833 31.3529 31.1776 31.2713
27.8949 29.9601 28.5579 27.6298
30.8064 25.2306 32.8695 29.6355
32.7327 31.6539 32.7224 32.3696
"""),
        rows("""
29.6629 31.0225 29.8737 25.9196 29.1196
29.4654 31.0074 29.8215 24.8697 28.7910
29.7082 31.0868 30.2119 26.1032 29.2775
27.2592 29.6782 28.1486 24.8427 27.4806
30.7186 31.2230 31.1688 25.9538 29.7660
""")]
    mean=lambda row: sum(row[:-1])/(len(row)-1)
    for row in [groups[0][3],rows('0.8949 0.8863 0.9234 0.8250')[0]]:
        print('ViWSNet 3D: listed, minimum, mean',row[-1],min(row[:-1]),mean(row))
        assert row[-1]+D('0.0001')<min(row[:-1])
    for i,g in enumerate(groups):
        for score in [lambda r:r[-1],mean]:
            assert sorted(range(len(g)),key=lambda j:score(g[j]),reverse=True)[:2]==[len(g)-1,2]
        gap=g[-1][-1]-g[2][-1]
        print(str(i+3)+'D: printed gap',gap,'equal-weight gap',mean(g[-1])-mean(g[2]))
        assert gap==D(['1.0983','0.4885'][i])
    assert groups[0][-1][-1]-groups[0][0][-1]==D('1.1517')

def W017():
    # Table 3, last two columns. RE-IQA has no DMC entries.
    a=rows("""
-0.354 -0.201
0.272 0.232
-0.041 -0.094
0.517 0.470
0.774 0.750
0.150 0.087
0.848 0.873
0.588 0.595
0.439 0.353
-0.379 -0.421
0.752 0.740
0.383 0.574
0.683 0.805
0.718 0.745
0.872 0.901
""")
    diff=[u-v for u,v in zip(a[6],a[12])]
    assert diff==[D('0.165'),D('0.068')]
    assert all(col[-1]>max(col[:-1]) for col in zip(*a))
    print('CLIP-IQA+ minus Q-Align',*diff,'ScoreNet-Align leads both')

if __name__=='__main__':
    if not __debug__: raise SystemExit('Run Python without -O.')
    checks={f.__name__:f for f in [W013,W014,W016,W017]}
    for code in sys.argv[1:] or checks:
        print(code)
        checks[code]()
