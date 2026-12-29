"""Check the identified passages and recalculate selected values.
核对所引原文并复算所列值。See the report for interpretation and limits.
"""
from decimal import Decimal as D
from pathlib import Path
import re
import fitz

def check(pdf):
    with fitz.open(pdf) as doc:
        pages=[' '.join(p.get_text().replace('\xad','').split()) for p in doc]
    def page(n): return pages[n-1]
    def require(n,*fragments):
        for text in fragments:
            assert text in page(n), (n,text)
    def numbers(text):return [D(t) for t in text.split()]
    require(1,'Jian Meng1,2','1Cornell University 2Huawei')
    require(2,'average of 12.14× and 13.29×')
    require(9,'GSM8K with 8-shot','34.1× end-to-end average speedup on all the math problems, as presented in Table 3.')
    require(15,'basic common QA tasks (e.g., PiQA)')
    require(8,'GSM8K (8-shot) Acc. (%) 79.68 77.40 80.33 81.41 Latency (s) 48.05 10.87 2.70 2.74 Speedup 1× 4.42× 17.80× 17.53× PiQA','14.62 4.21 0.43 1.05 Speedup 1× 3.47× 34.1× 13.92×')
    r=re.findall(r'Speedup (?:\(s\) )?1× ([\d.]+)× ([\d.]+)× ([\d.]+)×',page(8))
    middle=[D(v[1]) for v in r]
    assert middle==numbers('12.48 17.80 34.1 3.41 3.26 1.78')
    assert sum(middle)==D('72.83') and (sum(middle)/6).quantize(D('.01'))==D('12.14')
    def interval(num,den):
        a,b=D(num),D(den)
        h=D('.005')
        return (a-h)/(b+h),(a+h)/(b-h)
    assert interval('48.05','2.70')[1]<D('17.832')
    low,high=interval('14.62','0.43')
    assert low<D('34.1')<high
    print('Guided column',sum(middle)/6)
    require(6,'79.30 56.89 1.0 × FreeCache (This work) 77.18 9.02 6.32×')
    require(14,'Speedups are relative to the corresponding LLaDA baseline latency.','Block Length = 64 Baseline 79.30 56.89 1.00 × FreeCache (This work) 77.18 9.02 6.32 ×')
    require(8,'21.50 9.91 12.02 15.26 Speedup 1× 2.12× 1.78× 1.41×')
    for n,d,stated in [('56.89','9.02','6.32'),('21.50','9.91','2.12'),('21.50','12.02','1.78')]:
        lo,hi=interval(n,d)
        assert lo>D(stated)+D('.005') or hi<D(stated)-D('.005')
        print(n,d,'interval',lo,hi,'reported',stated)
    require(14,'Algorithm 1 and Algorithm 2')
    assert re.findall(r'Algorithm\s+(\d+)\s*:', ' '.join(pages))==['1']
    assert sum(t.count('Algorithm 2') for t in pages)==1

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'IXF930C6E12.pdf')
