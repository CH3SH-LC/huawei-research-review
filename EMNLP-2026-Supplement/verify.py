"""Offline integrity, navigation and arithmetic checks for this volume."""
import zlib,argparse,contextlib,csv,hashlib,io,re,runpy,sys,unicodedata
from pathlib import Path
def norm(value):
    return ''.join(c for c in unicodedata.normalize('NFKC',value).lower() if c.isalnum())
def verify():
    if not __debug__:raise RuntimeError("Run without -O")
    parser=argparse.ArgumentParser()
    parser.add_argument('--pdf',action='store_true',help='open every PDF and check the page count and first-page attribution with PyMuPDF')
    parser.add_argument('--verbose',action='store_true')
    args=parser.parse_args()
    if args.pdf:
        import fitz
    root=Path(__file__).resolve().parent
    manifest=(root/'SHA256SUMS').read_text('utf8').splitlines()
    files=set()
    for s in manifest:
        h,name=s.split('  ',1)
        file=root/name
        assert name not in files and root in file.resolve().parents,name
        files.add(name)
        assert hashlib.sha256(file.read_bytes()).hexdigest()==h,name
    actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and p.name!='SHA256SUMS' and '__pycache__' not in p.parts and '.git' not in p.parts}
    assert files==actual,files^actual
    with (root/'sources.csv').open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    ids=[r['id'] for r in rows]
    assert len(set(ids))==len(rows)==len(set(r['anthology_id'] for r in rows))
    assert {p.stem for p in (root/'reports').glob('*.md')}==set(ids)
    assert {p.stem for p in (root/'originals').glob('*.pdf')}==set(ids)
    assert {p.stem for p in (root/'checks').glob('*.py')}=={r['id'] for r in rows if r['check']!='visual'}
    for name in ['README.md','index.en.md']:
        index=(root/name).read_text('utf8')
        assert re.findall(r'\]\(reports/([^/]+?)\.md\)',index)==ids,name
        assert re.findall(r'\]\(originals/([^/]+?)\.pdf\)',index)==ids,name
    for file in root.rglob('*.md'):
        md=file.read_text('utf8')
        assert '\ufffd' not in md,file
        for dest in re.findall(r'\]\(([^)]+)\)',md):
            if dest.startswith(('https://','http://','#')): continue
            local=(file.parent/dest.split('#')[0]).resolve()
            assert root in local.parents and local.is_file(),(file,dest)
    checks=0
    for row in rows:
        k=row['id']
        src='https://aclanthology.org/'+row['anthology_id']
        assert row['source']==src+'/' and row['pdf_url']==src+'.pdf'
        pdf=root/'originals'/(k+'.pdf')
        assert format(zlib.crc32(pdf.read_bytes()),'08x')==row['anthology_crc32'],k
        assert row['sha256']+'  originals/'+k+'.pdf' in manifest
        report=(root/'reports'/(k+'.md')).read_text('utf8')
        assert row['sha256'] in report and row['author_affiliation_example'] in report and row['pdf_url'] in report,k
        for p in row['evidence_pages'].split('/'):
            assert 1<=int(p)<=int(row['pdf_pages']) and f'originals/{k}.pdf#page={p})' in report,k
        if args.pdf:
            with fitz.open(pdf) as doc:
                assert len(doc)==int(row['pdf_pages']) and not doc.needs_pass,k
                h=norm(doc[0].get_text())
                assert 'huawei' in h,k
                author=norm(row['author_affiliation_example'].split('·')[0]).rstrip('0123456789')
                if author not in h:
                    print(k,"Manually check first-page text extraction for",author)
        if row['check']=='visual':continue
        with contextlib.redirect_stdout(io.StringIO()) as out:
            sys.argv=[str(root/row['check'])]
            runpy.run_path(sys.argv[0],run_name='__main__')
        if args.verbose:print(k,out.getvalue().strip())
        checks+=1
    print(f"OK: {len(files)} files, {len(rows)} reports, {checks} calculation scripts, {len(rows)-checks} visual comparisons.")
    print("PDF metadata and Huawei text checked." if args.pdf else "PDF bytes checked by hash. Use --pdf for page counts and Huawei text.")
if __name__=='__main__':verify()
