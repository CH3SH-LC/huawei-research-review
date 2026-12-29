# Personalized Deep Research: A User-Centric Framework, Dataset, and Hybrid Evaluation for Knowledge Discovery
# https://arxiv.org/pdf/2605.10530v1
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'S09.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='3df084959621be5a2bc34a1a470c7c4b0be73e33b91503a795852d8058fe7257'
with fitz.open(p) as pdf:
 assert len(pdf)==8
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 4, 8]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert 'Substack [28]' in page(4) and 'Anonymous Authors' in page(4)
q=page(8).split('[28] ')[1].split('[29]')[0]
assert 'Author’s Name' in q and 'Title of the Article' in q and 'example.substack.com' in q
print(q)

