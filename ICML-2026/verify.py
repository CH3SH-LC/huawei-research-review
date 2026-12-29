"""Check package integrity, original pages and paper-specific calculations offline."""
import os,sys
sys.dont_write_bytecode=True
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[key]='1'
os.environ['CUDA_VISIBLE_DEVICES']='-1'
from pathlib import Path
import hashlib,json,re,unicodedata
import fitz
import checks

ROOT=Path(__file__).resolve().parent
def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def compact(t):
    return ''.join(c.lower() for c in unicodedata.normalize('NFKD',t) if c.isalnum())

def pdf_checks(item):
    path=ROOT/item['local_pdf']
    assert digest(path)==item['sha256'],path
    with fitz.open(path) as doc:
        assert doc.is_pdf and len(doc)==item['pages'] and not doc.needs_pass
        page1=compact(doc[0].get_text())
        for field in ('author_marker','affiliation_marker'):
            assert compact(item[field]) in page1,(path,item[field])
        assert item['author_marker'][-1]==item['affiliation_marker'][0]
        for page,sha in item['text_sha256'].items():
            page=doc[int(page)-1]
            raw=compact(page.get_text()).encode()
            assert hashlib.sha256(raw).hexdigest()==sha,(path,page.number+1,fitz.version)
    fitz.TOOLS.store_shrink(100)

def verify(ids):
    if not __debug__:
        raise RuntimeError('Assertions are required. Remove -O and PYTHONOPTIMIZE.')
    if hasattr(sys.stdout,'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    manifest=json.loads((ROOT/'manifest.json').read_text('utf8'))
    available={item['id'] for item in manifest}
    if not set(ids)<=available:
        raise SystemExit('Unrecognized ID(s): '+','.join(sorted(set(ids)-available)))
    count=files=calcs=discussions=0
    for line in (ROOT/'SHA256SUMS.txt').read_text('utf8').splitlines():
        sha,rel=line.split('  ',1)
        path=(ROOT/rel).resolve()
        assert path.is_relative_to(ROOT) and path.is_file() and digest(path)==sha,rel
        files+=1
    print('Package SHA-256 entries checked:',files)
    for item in manifest:
        n=item['id']
        if ids and n not in ids:
            continue
        discussion=item['kind']=='discussion'
        assert discussion==(item['tier'] is None)==(n in {'370','371'})
        discussions+=int(discussion)
        print('\n'+n,'Discussion' if discussion else 'Tier '+str(item['tier']),item['finding_en'])
        if item['local_pdf']:
            pdf_checks(item)
            print('PDF and page text checked:',item['evidence_pages'])
        else:
            assert n=='u65' and not item['text_sha256']
            print('Bibliographic exception. Read the caption locator in the report.')
        calc=getattr(checks,'case_'+n,None)
        assert bool(calc)==item['has_calculation'],n
        if calc:
            calc()
            calcs+=1
        else:
            print('Manual comparison. No arithmetic assertion.')
        count+=1
    print('\nFindings:',count-discussions,'Discussions:',discussions,'Calculation blocks across both:',calcs)
    print('Use the reports to check assumptions, transcriptions, proofs and inferences.')

if __name__=='__main__':
    verify(sys.argv[1:])
