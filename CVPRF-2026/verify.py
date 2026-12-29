"""Offline checks. Run with --images to also compare page counts and rendered crops."""
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parent

def require(ok,label):
    if not ok:
        raise ValueError(label)

def local(path):
    p = (root/path).resolve()
    require(root in p.parents and p.is_file(),path)
    return p

def read(path):
    return local(path).read_text(encoding='utf-8-sig')

def main():
    files = {}
    for line in read('SHA256SUMS.txt').splitlines():
        h, path = line.split('  ',1)
        require(path not in files and hashlib.sha256(local(path).read_bytes()).hexdigest()==h,path)
        files[path] = h
    manifest = json.loads(read('manifest.json'))
    with local('sources.csv').open(encoding='utf-8-sig',newline='') as f:
        sources = list(csv.DictReader(f))
    require(len(manifest)==len(sources)==len({r['doi'] for r in manifest}),'manifest')
    pages = {local('papers/F013-proof.pdf'):18}
    images = set()
    for d, source in zip(manifest,sources):
        code = d['code']
        require(source=={k:str(v) for k,v in d.items() if k!='evidence'},code)
        pages[local(d['file'])] = d['pages']
        report = read(d['report'])
        require(d['sha256']==files[d['file']], code)
        for k in ('zh','en','title','version','sha256','url','doi','author','file'):
            require(d[k] in report,code+' '+k)
        require(d['report'] in read('README.md') and d['report']+'#english' in read('index.en.md'), code)
        met = json.loads(read('metadata/'+code+'.json'))
        require(met['DOI'].lower()==d['doi'].lower() and met['publisher']=='IEEE', code)
        require('CVPRF' in met['container-title'][0],code)
        require(any('huawei' in str(a['affiliation']).lower() and a['given']+' '+a['family']==d['author']
                    for a in met['author']),code)
        for e in d['evidence']:
            require(e['file'] in report and e['file'] in files and e['file'] not in images,e['file'])
            images.add(e['file'])
            require(1<=e['page']<=pages[local(e['pdf'])],e)
            if '--images' in sys.argv:
                import pymupdf as pdf
                with pdf.open(local(e['pdf'])) as doc:
                    require(len(doc)==pages[local(e['pdf'])],e['pdf'])
                    pix = doc[e['page']-1].get_pixmap(matrix=pdf.Matrix(2,2),clip=pdf.Rect(e['rect']),
                                                       alpha=False,annots=False)
                    img = pdf.Pixmap(str(local(e['file'])))
                    require((pix.width,pix.height,pix.samples)==(img.width,img.height,img.samples),e['file'])
    count = 0
    for path in files:
        if not path.endswith('.md'): continue
        for link in re.findall(r'\]\(([^)\s]+)\)',read(path)):
            if link.startswith('https://'): continue
            href,_,anchor = link.partition('#')
            target = local(Path(path).parent/href if href else path)
            if anchor.startswith('page='):
                require(1<=int(anchor[5:])<=pages[target],link)
            elif anchor=='english':
                require('id="english"' in read(target),link)
            elif re.fullmatch(r'L\d+',anchor):
                require(read(target).splitlines()[int(anchor[1:])-1].startswith('def '+Path(path).stem+'('),link)
            count += 1
    require({local(f) for f in files if f.endswith('.pdf')}==set(pages),'papers')
    require({f for f in files if f.endswith('.png')}==images,'images')
    print('Files hashed',len(files),'reports',len(manifest),'PDFs',len(pages),'pages',sum(pages.values()),
          'excerpts',len(images),'links',count)
    if '--images' in sys.argv: print('Excerpt pixels verified')

if __name__=='__main__':
    main()
