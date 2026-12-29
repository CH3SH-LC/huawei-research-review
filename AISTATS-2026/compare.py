"""Verify pinned author sources without saving or executing remote code."""
import csv,hashlib,urllib.request
from pathlib import Path
with Path(__file__).with_name('upstream.csv').open(encoding='utf-8-sig',newline='') as f:
    for row in csv.DictReader(f):
        if not row['url'].startswith('https://'):
            raise ValueError(row['url'])
        with urllib.request.urlopen(row['url'],timeout=30) as stream:
            content=stream.read(5_000_001)
        if len(content)>5_000_000 or hashlib.sha256(content).hexdigest()!=row['sha256']:
            raise ValueError('Size or digest mismatch: '+row['view'])
        print('Verified',row['id'],row['view'])
