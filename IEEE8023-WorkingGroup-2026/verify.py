from pathlib import Path
import hashlib,sys,subprocess,json
root=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('Do not disable assertions')
manifest=(root/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines()
for row in manifest:
 digest,name=row.split('  ',1)
 assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,name
for item in json.loads((root/'cases.json').read_bytes()):
 subprocess.run([sys.executable,'-B',str(root/'checks'/(item['id']+'.py'))],check=True)
print(len(manifest),'files verified')
