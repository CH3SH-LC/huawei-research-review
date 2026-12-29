"""Offline arithmetic and table checks from the accompanying Findings reports."""
from pathlib import Path
from decimal import Decimal as D
from fractions import Fraction as F
from math import log, isclose
import csv

def check(condition, label):
    if not condition:
        raise ValueError(label)

def F013():
    # Ties for both environment-level success and exact action matching.
    # Swap action identifiers. P(A|old) = P(B|new) = q.
    choices = [F(1,100), F(99,100)]
    def semantic_loss(q):
        return -q * log(q) - (1-q) * log(1-q)
    check(isclose(*map(semantic_loss, choices)), 'symmetric rewards')
    for sign in (1, -1):
        syntax = min(choices, key=lambda q: sign*log(q))
        check(syntax == (choices[0] if sign == 1 else choices[1]), 'Eq. 1')
        semantic = syntax
        for exact in (False, True):
            def success(q, changed):
                p = (1-q, q) if changed else (q, 1-q)
                return p[int(changed)] if exact else sum(p)
            gap1 = success(syntax,False) - success(syntax,True)
            gap2 = success(semantic,True) - success(syntax,True)
            check(gap1 == gap2 == 0, 'strict inequalities')
            print('F013', 'printed' if sign==1 else 'cross-entropy', 'exact' if exact else 'task',
                  'q=',syntax, 'gaps:',gap1,gap2)

def F003():
    table = Path(__file__).parent / 'worksheets' / 'F003.csv'
    with table.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    check(len(rows)==30, '10 methods x 3 metrics')
    failures = []
    for row in rows:
        values = [D(row[f'D{i:02d}']) for i in range(1,21)]
        avg = sum(values)/20
        gap = abs(avg-D(row['Table1']))
        if gap>D('.10'):
            print('F003', row['method'],row['metric'],sum(values),avg,'gap',gap)
            failures.append((row['method'],row['metric'],avg))
    check(failures==[('KECTAC','NMI',D('58.19')),('KECTAC','ACC',D('59.15')),
                     ('KECTAC','ARI',D('40.455'))], 'Table 6 vs Table 1')

def F007():
    check(595-555 == 40 and 599-555 == 44 and (609-595,609-599)==(14,10), 'half data')
    check(515-373 == 142 and 142-138>1.5 and 700-470==230,'10% data')
    print('F007 50% data: 4.0 or 4.4 points. 10% data: 14.2 and 23.0 points.')

def F010():
    check(5538-5407==131 and all(s<c for s,c in [(6359,6802),(3795,4826),
                                                 (5231,6512),(4302,5407)]),'protocols')
    check(8308-7948==360 and 8359-8027==332,'FSU')
    print('F010 InternVL3-8B: +1.31 points. Pangu: +3.60. Qwen: +3.32.')

if __name__=='__main__':
    F013()
    F003()
    F007()
    F010()
