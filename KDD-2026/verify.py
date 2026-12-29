from pathlib import Path
import csv,hashlib,re,subprocess,sys
import fitz
if not __debug__:raise RuntimeError("Run without -O")
base=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
manifest={line[66:]:line[:64] for line in (base/'SHA256SUMS').read_text('utf8').splitlines()}
assert set(manifest)=={f.relative_to(base).as_posix() for f in base.rglob('*') if f.is_file() and f.name!='SHA256SUMS' and '__pycache__' not in f.parts}
for name,h in manifest.items():
 f=base/name
 assert sha(f)==h,name
 if f.suffix=='.md':
  for link in re.findall(r'\]\(([^)]+)\)',f.read_text('utf8')):
   if not link.startswith(('https://','http://','#')):assert (f.parent/link.split('#')[0]).is_file(),link
with (base/'sources.csv').open(encoding='utf-8-sig') as src:rows=list(csv.DictReader(src))
for row in rows:
 k=row['ID']
 p=base/'originals'/(k+'.pdf')
 assert sha(p)==row['SHA256']
 with fitz.open(p) as doc:
  assert len(doc)==int(row['Pages'])
  assert re.search(r'huawei|华为',doc[0].get_text(),re.I)
 subprocess.run([sys.executable,'-B',str(base/'checks'/(k+'.py'))],check=True,stdout=None if '--verbose' in sys.argv else subprocess.DEVNULL)
 print(k,'OK')
print(len(rows),'papers',len(manifest),'hashed files')
