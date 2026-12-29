from pathlib import Path
import hashlib,sys,subprocess,json,re
if not __debug__:raise RuntimeError('Run without -O')
r=Path(__file__).resolve().parent
for line in (r/'SHA256SUMS.txt').read_text('utf8').splitlines():
 h,p=line.split('  ',1)
 with (r/p).open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==h,p
for p in r.rglob('*.md'):
 for link in re.findall(r'\]\(([^)]+)\)',p.read_text('utf8')):
  if not link.startswith('https://'):assert (p.parent/link.split('#')[0]).is_file(),link
for a in json.loads((r/'cases.json').read_text('utf8')):
 subprocess.run([sys.executable,'-B',str(r/'checks'/(a['id']+'.py'))],check=True)
print('OK')
