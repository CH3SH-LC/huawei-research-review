# https://arxiv.org/pdf/2611.13199v1
from pathlib import Path
from fractions import Fraction as F
import sys,hashlib,math,fitz
if not __debug__:raise SystemExit('Run with assertions enabled')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261113199.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='c5ed8e595274f054793b2d5455b31d33e8f24bc7339a26048cf5e8784afc787a'
with fitz.open(pdf) as doc:
    assert len(doc)==9
    text={n:' '.join(doc[n-1].get_text().split()) for n in [1, 2, 3, 4, 5, 6, 8]}
def p(n):return text[n]
assert 'Huawei' in p(1)
print('R261113199 PDF verified')
assert 'Huawei Heisenberg Research Center' in p(1)
def caption(n,i):
    return p(n).split(f'Figure {i}: ')[1].split('under one configuration.')[0]+'under one configuration.'
assert caption(4,4)==caption(8,7) and 't-SNE visualization' in caption(4,4)
assert 't-SNE dim 1 t-SNE dim 2' in p(4)
assert all(x in p(8) for x in ['Window Index','Scaled IPS','Error Bound Predicted IPS Actual IPS','Fig. 7 shows a detailed execution trace of water_spatial'])
print('Identical captions, different axes and legends.')


assert '90th-percentile MAPE over the train set' in p(5)
assert 'constructed from the validation set' in p(6) and 'MAPE values of training points in each cluster' in p(6)
assert 'eight raw PMC features' in p(3) and 'IPC' in p(3)
print('Figure 5: validation. Text: training.')

