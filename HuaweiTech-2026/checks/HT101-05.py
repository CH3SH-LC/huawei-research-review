from pathlib import Path
import hashlib,sys,re,fitz,json
if not __debug__:raise RuntimeError('Run without -O')
root=Path(__file__).resolve().parents[1]
id=Path(__file__).stem
a=next(x for x in json.loads((root/'cases.json').read_text('utf8')) if x['id']==id)
def digest(path):
 with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def txt(page):return ''.join(page.get_text().split())
paper=root/'papers'/(id+'.pdf')
full=root/'sources/HuaweiTech-101-cn.pdf'
assert digest(full)==a['source_sha256'] and digest(paper)==a['sha256']
with fitz.open(paper) as d,fitz.open(full) as m:
 start,end=a['source_pages']
 assert len(d)==end-start+1==a['pages']
 for j,page in enumerate(d):
  original=m[start-1+j]
  assert txt(page)==txt(original) and page.rect==original.rect
  assert page.read_contents()==original.read_contents()
 pages=[txt(page) for page in d]
 assert '印刷日期：2026年6月' in txt(m[1])

assert '杨扬华为运营商销售部总裁' in pages[0]
assert '2025年，华为的研发投入持续保持高位，同比增长超过10%' in pages[1]
year=root/'sources/AnnualReport2025-cn-p64.pdf'
assert digest(year)==a['reference']['sha256']
with fitz.open(year) as d:
 t=txt(d[0])
 assert '（人民币百万元）2025年2024年同比变动' in t
 new,old,displayed=re.search(r'研发费用([0-9,]+)(?=179,687)(179,687)(7[.]0)%',t).groups()
 new,old=[int(x.replace(',','')) for x in (new,old)]
 assert [new,old]==[192310,179687]
 rate=(new-old)*100/old
 assert round(rate,1)==float(displayed) and rate<10
 print('RMB million',new,old,'YoY %',rate)
if len(sys.argv)>1:
 path=Path(sys.argv[1])
 assert digest(path)==a['reference']['source_sha256']
 with fitz.open(path) as d:assert txt(d[63])==t
