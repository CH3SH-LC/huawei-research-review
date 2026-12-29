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

assert '卢力勃华为南部非洲运营商销售部' in pages[0]
assert '订购带宽≤15Mbps（如图2）' in pages[0] and '图3：大多数用户的带宽≤15Mbps' in pages[0]
with fitz.open(paper) as d:
 pg=d[1]
 bars=sorted((r.x0,r.height) for dr in pg.get_drawings() for r in (dr['rect'],)
             if dr['fill'] and 80<r.x0<425 and 9<r.width<11 and abs(r.y1-603.1)<.25)
 assert len(bars)==11
 for i,label,category in [(2,'32.1%','服装店'),(9,'30.3%','小型酒店')]:
  x,h=bars[i]
  for word in (label,category):
   assert any(abs((b.x0+b.x1)/2-x-5)<6 and 520<b.y0<628 for b in pg.search_for(word))
  print(category,label,round(h,3),'pt')
 assert 32.1>30.3 and bars[2][1]<bars[9][1]/2
 print('height ratio',bars[2][1]/bars[9][1], 'label ratio',32.1/30.3)
