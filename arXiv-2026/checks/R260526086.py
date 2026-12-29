# Public author manuscript https://arxiv.org/pdf/2605.26086v1
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260526086.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='6d96de563afe2ce48af2b94a4a867839b4dc8db51c7230ee6a693a20eb005260'

with fitz.open(pdf) as doc:
 def page(n):return ' '.join(doc[n-1].get_text().split())
 assert 'Huawei' in page(1)

 a,b=page(7),page(13)
 assert '150 CLI-only tasks and 50 CLI+GUI tasks' in b and 'Pass@1' in a
 bad=[]
 for name in ['Qwen3.5-27B','Qwen3.6-27B','MiniMax-M2.7','Kimi-K2.6','GLM-5.1','Claw-Anything-Qwen3.5-27B','Claude Sonnet 4.5','Claude Opus 4.7','GPT-5.5']:
  pat=re.escape(name)
  x,y=map(float,re.search(pat+r' (\d+\.\d) (\d+\.\d)',b).groups())
  total=float(re.search(pat+r' (?:\[\d+\]|\(ours\)) \S+ 0\.\d+ (\d+\.\d)',a).group(1))
  avg=(150*x+50*y)/200
  if abs(avg-total)>.100001:bad.append(name)
  print(name,round(avg,3),total)
 assert bad==['Claude Sonnet 4.5'] and 27.825+.05<28-.05
