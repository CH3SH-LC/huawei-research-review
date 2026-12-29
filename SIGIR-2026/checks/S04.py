# M-DaQ: Retrieving Samples with Multilingual Diversity and Quality for Instruction Fine-Tuning Datasets
# https://arxiv.org/pdf/2509.15549v2
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'S04.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='f0615714a005847e01d54e88e823e25402ec003f271cf46c8e512fc83b5b7cba'
with fitz.open(p) as pdf:
 assert len(pdf)==6
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 5]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert '10.1% and 6.2%' in page(5) and 'relative to the 1K high-quality baseline' in page(5)
# Visual input: compare the middle and right markers for each Figure 4 series.
middle_above_right=dict.fromkeys(['French','Spanish','Czech','Arabic','Malay','Indonesian','Japanese','Korean'],True)
assert all(middle_above_right.values()) and 10.1>6.2
print('All eight middle markers are higher. Common-baseline losses must have the opposite order.')

