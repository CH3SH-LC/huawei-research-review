# Public author manuscript https://arxiv.org/pdf/2605.05607v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260505607.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='d798e809951bb598ea1f775df99d8ae9959dbf124a080a8d49113fcea0255c54'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'Huawei' in p(1)

import json
assert 'GPT-OSS-120B 2880 2880 64 4096 64 4 Qwen3-235B 4096 1536 128 4096 128 8' in p(12)
root=Path(sys.argv[2]) if len(sys.argv)>2 else Path(__file__).resolve().parent/'N76'
def config(n,h):
 raw=(root/n).read_bytes()
 assert hashlib.sha256(raw).hexdigest()==h
 return json.loads(raw)
a=config('openai.json','933aeb666a3fd851133ddd7686414f369bc564c4185fb5704416550879f10566')
b=config('Qwen.json','0ecd5d6fe6f2db6739e4e36ab06b88ebe7bd013ef31b9583f43796059a2b23a4')
assert [a[k] for k in ('hidden_size','num_attention_heads','num_local_experts','num_experts_per_tok')]==[2880,64,128,4]
assert [b[k] for k in ('hidden_size','moe_intermediate_size','num_attention_heads','num_experts','num_experts_per_tok')]==[4096,1536,64,128,8]
print('GPT-OSS experts, paper and release',64,a['num_local_experts'])
print('Qwen3 heads, paper and release',128,b['num_attention_heads'])
