from pathlib import Path
import sys,hashlib,subprocess,json,re
if not __debug__: raise SystemExit('Run without -O')
p=Path(__file__).resolve().parent
for line in (p/'SHA256SUMS.txt').read_text('utf8').splitlines():
    h,q=line.split('  ',1)
    assert hashlib.sha256((p/q).read_bytes()).hexdigest()==h,q
for f in p.rglob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)',f.read_text('utf8')):
        if not link.startswith('https://'): assert (f.parent/link.split('#')[0]).is_file(),link
for case in json.loads((p/'cases.json').read_text('utf8')):
    n=case['id']
    assert hashlib.sha256((p/'papers'/(n+'.pdf')).read_bytes()).hexdigest()==case['sha256']
    subprocess.run([sys.executable,'-B',str(p/'checks'/(n+'.py'))],check=True)
print('OK')
