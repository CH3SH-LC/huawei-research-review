"""IJCAI 2026 · direct arithmetic on values transcribed from the cited tables."""
from decimal import Decimal as D
import sys

def J001():
    # Table 3, with AG minus without AG. TTFT, TPOT, memory and performance.
    on=[D(x) for x in '0.474 0.024 11.6 67.6'.split()]
    off=[D(x) for x in '0.381 0.024 11.6 67.2'.split()]
    delta=[a-b for a,b in zip(on,off)]
    assert delta==[D('0.093'),0,0,D('0.4')]
    print('TTFT (ms), TPOT (s), memory (GB), score (pp):',delta[0]*1000,*delta[1:])

def J002():
    # Table 2. Each triple gives SNR, Flip and QSI, in that order.
    for name,full,without in [('Math','2.41 18.1 3.93','2.70 19.8 3.72'),
                              ('Time','3.36 21.5 3.68','4.02 22.5 3.63')]:
        changes=[D(x)-D(y) for x,y in zip(without.split(),full.split())]
        assert changes[0]>0 and changes[1]>0 and changes[2]<0
        print(name,'without SC minus full: SNR, flip, QSI',*changes)

def J004():
    # Table 1: en, zh, overall. Table 2: five pairs of Acc / Sim.
    blocks=[
        ('Table 1 Qwen2.5','67.52 69.39 68.46','69.88 73.65 71.77','2.36 4.26 3.31'),
        ('Table 1 Qwen3','68.20 74.25 71.23','72.67 77.43 75.05','4.47 3.14 3.82'),
        ('Table 2 AuroraCap','43.50 2.27 32.07 1.68 35.92 1.84 39.02 1.97 41.30 2.15',
         '44.10 2.35 34.57 1.77 36.02 1.98 40.65 2.77 43.04 2.21',
         '0.60 0.08 2.50 0.09 0.10 0.14 1.63 0.80 1.74 0.06'),
        ('Table 2 Qwen3','47.66 2.69 38.28 1.35 39.98 2.16 42.36 2.56 55.56 2.59',
         '48.82 2.97 39.58 1.75 41.62 2.59 43.59 2.87 57.58 2.71',
         '1.16 0.32 1.30 0.40 1.64 0.43 1.23 0.31 2.02 0.12')]
    # Short similarity is the fourth number of each VDC row.
    assert D(blocks[2][2].split()[3])>D(blocks[3][2].split()[3])
    same=0
    errors=[]
    for table,b,a,out in blocks:
        for j,(before,after,reported) in enumerate(zip(b.split(),a.split(),out.split(),strict=True),1):
            actual=D(after)-D(before)
            difference=actual-D(reported)
            if difference:
                assert abs(difference)>3*D('0.005')
                errors.append(difference)
                print(table,'position',j,'calculated',actual,'printed',reported)
            else:
                same+=1
    assert errors==[D('0.04'),D('-0.04')] and same==24
    print(same,'other cells match')

if __name__=='__main__':
    if not __debug__: raise SystemExit('Run without -O.')
    checks={f.__name__:f for f in (J001,J002,J004)}
    for code in sys.argv[1:] or checks:
        print(code)
        checks[code]()
