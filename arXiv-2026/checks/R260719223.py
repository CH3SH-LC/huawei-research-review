# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260719223.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'cddfaf7cdcd8765fa1cdc9e0fba3b5ce6e2fe6de0efb4a876eb848f96d5bbd1c', 'PDF version mismatch'
print('R260719223', 'PDF SHA-256 OK')
# C=32. Reported speedups in hundredths. AdaFlash first.
for table,a,b,dataset in [
    (1,[205,159,432,233,123,185],[204,160,430,226,123,183],'GSM8K'),
    (8,[207,184,176,148],[186,159,177,146],'OpenCodeInstruct'),
    (9,[190,149,174,137],[177,141,148,143],'CodeAlpaca')]:
    j=['MathQA','GSM8K','OpenCodeInstruct','CodeAlpaca'].index(dataset)
    assert a[j]<b[j] and sum(a)>sum(b)
    print(table,dataset,a[j]/100,b[j]/100,'means',sum(a)/len(a)/100,sum(b)/len(b)/100)

import fitz, re
with fitz.open(pdf) as doc:
    assert 'COLM 2026 Workshop' in doc[0].get_text() and 'Huawei Foundation Model Dept' in doc[0].get_text()
    pg=doc[7]
    assert 'The best results are highlighted in bold' in ' '.join(pg.get_text().split())
    spans=[s for block in pg.get_text('dict',flags=0)['blocks'] for line in block.get('lines',[]) for s in line['spans']]
    for y,val,bold in [(343.45,'1.59',True),(316.92,'1.60',False)]:
        hit=[s for s in spans if abs(s['bbox'][0]-239.13)<.2 and abs(s['bbox'][1]-y)<.2 and s['text']==val]
        assert len(hit)==1 and ('Bold' in hit[0]['font'])==bold
        print('Table 1, Q3-30B, C=32, GSM8K',val,hit[0]['font'])
    for page,group,expected in ((8,6,32),(19,6,16),(21,4,16),(22,4,8)):
        text=' '.join(doc[page-1].get_text().split())
        rows=re.findall(r'(?<![.\d])(1|32|64|128) ((?:\d\.\d\d× \d\.\d\d ?){'+str(group+1)+'})',text)
        assert len(rows)==expected
        for i,(concurrency,row) in enumerate(rows):
            v=[int(t.replace('.','')) for t in re.findall(r'\d\.\d\d',row)]
            for values in (v[::2],v[1::2]):
                assert abs(sum(values[:-1])-group*values[-1])<group
        print('Rounding check, page / rows checked',page,len(rows))
