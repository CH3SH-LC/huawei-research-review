# Public author manuscript https://arxiv.org/pdf/2602.06142v3
from pathlib import Path
import hashlib,sys,fitz,re
if not __debug__:raise RuntimeError('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260206142.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='e6096cbc5a89aa4ae2b5954c789b806ac26187f34fa4a3d6b3156904e086ff3f'

with fitz.open(pdf) as doc:
 pages=['']+[' '.join(page.get_text().split()) for page in doc]
def p(n):return pages[n]
assert 'huawei' in p(1).lower()

def averages(n,width):
 t=p(n).split('Average')[0].split('automotive_bitcount')[1].split()
 assert len(t)==25*(width+1)-1
 return [sum(map(float,t[j::width+1]))/25 for j in range(width)]
a,b=averages(16,9),averages(17,7)
assert '732.55 320.443 Table 6.' in p(16)
assert '95.42 310 145 Table 7.' in p(17)
assert [round(x,2) for x in b[:5]]==[3.80,40.68,40.38,231.09,95.42]
assert b[-2:]==[384.4,164.56]
assert [round(a[j],2)for j in (0,7,8)]==[7.51,757.56,315.14]
print(a,b)


assert '1.6%, 2%, 1.4%, and 1.1% speedup versus' in p(17) and 'MiCOMP on 10, 50, 100, and 500' in p(18)
assert '1.009 1.023 1.028 1.031' in p(18) and '1.025 1.035 1.039 1.041' in p(18)
for u,v,z in [(1.035,1.023,1.28),(1.039,1.028,1.18)]:
 assert 100*((u+.0005)/(v-.0005)-1)<z
 print(100*(u/v-1))
q=p(21).split('Runtime Speedup')[0].split('Inlining Percentage')[-1].split()
assert len(q)==55*8 and all(v.endswith('.c')for v in q[::8])
assert [sum(map(int,q[h::8]))for h in (3,6)]==[354352,353728]
assert '354 KB' in p(21) and '324 KB' in p(21)
print(353728/1000,353728/1024)



assert '156, 781, 3096, 19k' in p(7) and 'computed as the summation' in p(7) and '5 4k 0.97' in p(9)
assert sum(5**j for j in range(6))==3906

