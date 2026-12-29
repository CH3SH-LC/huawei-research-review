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
    from fractions import Fraction as Q
    require(1,'Under review as a conference paper at ICLR 2027','Huawei, Austria')
    require(8,'a sixth of the objects')
    require(21,'COCO mAP at IoU 0.5 to 0.95','962 boxes on the 100 crops','the number reads as the share','RFA keeps a sixth')
    require(22,'0.153 0.331 0.158','0.661 0.859 0.785','0.754 0.929 0.865')
    # Synthetic single-class examples. No ignored or crowd boxes.
    # The 100 images are indexed 0..99. Reference j is in image j % 100.
    # Distinct exact matches reuse the first n references; other detections
    # have zero overlap. Give every false positive a higher score.
    def precision_at_recall(nfalse,ntrue,ngt=962):
        assert 0<ntrue<=ngt
        assert max((nfalse+99-i)//100+(ntrue+99-i)//100 for i in range(100))<100
        # Cumulative TP and precision at each rank, followed by the
        # monotone precision envelope. All ten IoU thresholds give
        # the same matches because all overlaps are zero or one.
        count=0
        curve=[]
        for rank in range(1,nfalse+ntrue+1):
            count += int(rank>nfalse)
            curve.append([count,Q(count,rank)])
        for i in range(len(curve)-2,-1,-1):
            curve[i][1]=max(curve[i][1],curve[i+1][1])
        q=[]
        j=0
        for i in range(101):
            while j<len(curve) and 100*curve[j][0] < i*ngt:
                j+=1
            q.append(curve[j][1] if j<len(curve) else Q(0))
        return sum(q)/101,Q(count,ngt),sum(bool(v) for v in q)
    a=precision_at_recall(5,153)
    b=precision_at_recall(5326,962)
    assert a==(Q(16*153,101*158),Q(153,962),16)
    assert b==(Q(962,6288),Q(1),101)
    for x in a,b:
        assert round(x[0],3)==Q(153,1000)
        print('Synthetic AP, matched share, nonzero recall grid points',float(x[0]),float(x[1]),x[2])
    # Table 13, central estimates and their precision of display.
    require(22,'RFA minus baseline on the same crops','BDD night 50 0.013 ± 0.004 0.023 ± 0.006 −0.008 ± 0.005')
    require(5,'re-scoring unchanged crops moves KID')
    t=page(22).split('Table 13:')[-1].replace('−','-')
    matches=re.findall(r'([+-]?\d+\.\d+)\s*±\s*([0-9.]+)',t)
    assert len(matches)==42,len(matches)
    bad=[]
    for j in range(14):
        x,y,z=map(lambda p:D(p[0]),matches[3*j:3*j+3])
        tolerance=sum(D('0.5')*D(10)**v.as_tuple().exponent for v in [x,y,z])
        if abs(x-y-z)>tolerance:
            bad.append((j,x-y,z,tolerance))
    assert bad==[(8,D('-.010'),D('-.008'),D('.0015'))]
    print('Table 13: index, subtraction, reported, max rounding residual',bad)
    require(13,'Table 4: Loss weights','Table 5: Training configuration of every RFA')
    require(19,'Two settings follow the decoder','an added RGB identity term','26.8 dB','29.1 dB','almost losslessly (Table 9)')
    require(20,'only the decoder changes','0.0277 / 116.8 0.0201 / 108.9')
    t9,t10=page(20).split('Table 10:',1)
    assert 'PSNR' in t9 and 'RAEv2' not in t9 and '23-layer sum' in t10
    assert '26.8' not in t9 and '29.1' not in t9
    print('Table 9 has no RAEv2 reconstruction row. Table 10 reports distribution scores.')
    require(14,'pixel for pixel (MAE 0.018, correlation 1.000)')
    assert D('0.018')-D('0.0005')>0

if __name__=='__main__':
    check(Path(__file__).resolve().parents[1]/'papers'/'R260937330.pdf')
