"""核对文件和逐篇复算。Verify file integrity and repeat the paper-level checks."""
from pathlib import Path
import argparse
from contextlib import ExitStack
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent

def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()

def check_files():
    seen = set()
    for line in (ROOT / 'SHA256SUMS.txt').read_text('utf8').splitlines():
        s, name = line.split('  ', 1)
        p = (ROOT / name).resolve()
        if ROOT not in p.parents or name in seen or not p.is_file() or digest(p) != s:
            raise RuntimeError(name)
        seen.add(name)
    actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file()
              and not {'__pycache__', '.venv', '.git'}.intersection(p.parts)
              and p.name not in {'SHA256SUMS.txt', '.DS_Store', 'Thumbs.db'} and p.suffix != '.pyc'}
    if seen != actual:
        raise RuntimeError(str(sorted(seen ^ actual))[:500])
    print('文件校验通过 / File hashes verified', len(seen))

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('id', nargs='*', help='编号 / report IDs')
    ap.add_argument('--hashes', action='store_true', help='仅验文件 / check files only')
    ap.add_argument('--images', action='store_true', help='由 PDF 重绘截图 / compare rendered image pixels')
    args = ap.parse_args()
    if not __debug__ or os.environ.get('PYTHONOPTIMIZE'):
        raise SystemExit('请启用断言 / Run without Python optimization')
    check_files()
    rows = json.loads((ROOT / 'manifest.json').read_text('utf8'))
    ids = {x['id'] for x in rows}
    if not set(args.id) <= ids or len(rows) != len(ids):
        raise ValueError('请检查编号 / Check the report IDs')
    if len({x['sha256'] for x in rows}) != len(rows):
        raise ValueError('原文文件重复 / Duplicate source PDFs')
    if args.hashes:
        return
    import fitz
    n = 0
    for x in rows:
        k = x['id']
        if args.id and k not in args.id:
            continue
        if not re.fullmatch('[A-Z0-9]+', k):
            raise ValueError(k)
        pdf = ROOT / 'papers' / (k + '.pdf')
        report = ROOT / 'reports' / (k + '.md')
        code = ROOT / 'checks' / (k + '.py')
        if digest(pdf) != x['sha256'] or not code.is_file() or not report.is_file():
            raise RuntimeError(k)
        with ExitStack() as stack:
            d = stack.enter_context(fitz.open(pdf))
            extra = x.get('supplement')
            if extra:
                sfile = ROOT / extra['file']
                if ROOT not in sfile.resolve().parents or digest(sfile) != extra['sha256']:
                    raise ValueError(k)
                supplement = stack.enter_context(fitz.open(sfile))
                if len(supplement) != extra['pages']:
                    raise ValueError(k)
            if len(d) != x['pages'] or not x['clips']:
                raise ValueError(k)
            for shot in x['clips']:
                pg = (supplement if shot.get('supplement') else d)[shot['page'] - 1]
                image = ROOT / shot['file']
                if ROOT not in image.resolve().parents or not image.is_file():
                    raise RuntimeError(str(image))
                if args.images:
                    a = pg.get_pixmap(matrix=fitz.Matrix(*shot['scale']), clip=fitz.Rect(shot['box']), alpha=False)
                    b = fitz.Pixmap(str(image))
                    if (a.width, a.height, a.samples) != (b.width, b.height, b.samples):
                        raise RuntimeError('像素不同 / Rendering differs ' + str(image))
        print('\n', k, x['title'], flush=True)
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, '-B', '-X', 'utf8', str(code)], cwd=tmp, check=True, timeout=120)
        n += 1
    print('论文检查通过 / Paper checks passed', n)
if __name__ == '__main__':
    main()
