# Public author manuscript https://arxiv.org/pdf/2608.05541v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260805541.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='02c146b3fea344a4ca2e68302722963fc8be131b22768161fc872ff9f1a98632'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

import sys,hashlib
base=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parent/'N278'
for size in ('0.5','1.5'):
 model='Qwen2.5-'+size+'B-Instruct'
 assert f'{model} Base LLM Qwen License https://huggingface.co/Qwen/{model}' in p(19)
 f=base/(model+'-LICENSE.txt')
 raw=f.read_bytes()
 assert hashlib.sha256(raw).hexdigest()=='832dd9e00a68dd83b3c3fb9f5588dad7dcf337a0db50f7d9483f310cd292e92e'
 assert 'Apache License Version 2.0' in ' '.join(raw[:220].decode().split())
 print(model,'Qwen License in Table 14, Apache License Version 2.0 in LICENSE')
