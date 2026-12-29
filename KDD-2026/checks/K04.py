# Exploring Recommender System Evaluation: A Multi-Modal User Agent Framework for A/B Testing
# https://arxiv.org/pdf/2601.04554v1
from pathlib import Path
import sys,hashlib,re,math,fitz
if not __debug__:raise RuntimeError('Run without -O')
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'originals'/'K04.pdf'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='bbc499953a7786da483cdca6716c2be8ee0f7b594f26ea8102ae575c7943637a'
with fitz.open(p) as pdf:
 assert len(pdf)==12
 text={n:' '.join(pdf[n-1].get_text().replace(chr(173),'').split()) for n in [1, 3, 7, 8, 9]}
def page(n):return text[n]
assert 'Huawei' in page(1)

assert '2017-06-28' in page(9) and 'Movie Count - 3952' in page(3)
assert 'Movie ID Only 0.2850 0.2097' in page(7) and 'All 0.2891 0.2094' in page(7) and 'drops across all metrics' in page(7)
print('CVR',.2097-.2094)

# Optional second parameter: directory containing raw files from the linked commits.
expected={'README.md': 'dbb5b6df6145d5e288d0e38dd459101a01681880c4eae97d1d63448ed226b277', 'movie_lens.py': 'bfa8f5df4aa842e4f608ccdff0ec255fe69e086491762485a34b2f7cce18d0c5', 'movies.dat': '0140fc2356357c1a851d0f52e893a1e4d3696df632c4141cea8d5bc3d621f0b9', 'movies_details_clean.csv': 'a60ef089854bb41ffec860f1113af524102873bf706be4047837864326c9a0d8'}
if len(sys.argv)>2:
 def external(name):
  data=(Path(sys.argv[2])/name).read_bytes()
  assert hashlib.sha256(data).hexdigest()==expected[name]
  return data.decode('latin1' if name=='movies.dat' else 'utf-8-sig')
else:
 print('External files not passed. PDF and numerical checks only.')

if len(sys.argv)>2:
 import csv,io
 assert 'wlzhang2020/MM-ML-1M' in external('README.md')
 loader=external('movie_lens.py')
 assert 'item_info = self.get_item_info(movie_id)' in loader and 'movies_details_clean.csv' in loader
 films={int(x.split('::')[0]):x.split('::')[1] for x in external('movies.dat').splitlines()}
 rows=[r for r in csv.DictReader(io.StringIO(external('movies_details_clean.csv'))) if r['Id']=='1073']
 assert len(films)==3883 and max(films)==3952 and films[1073].endswith('(1971)')
 assert len(rows)==1 and rows[0]['Title'].startswith('Tom and Jerry: Willy Wonka') and rows[0]['Release Date']=='2017-06-28'
 print(films[1073],rows[0]['Title'])

