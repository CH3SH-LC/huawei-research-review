"""Read the signed PDF, verify its version and check printed values locally.
用 PyMuPDF 核对署名作者稿和指定表格。脚本只读 PDF，不调用任何模型。
"""
from pathlib import Path
from decimal import Decimal as D, ROUND_HALF_UP
import hashlib
import re
import sys
import fitz


def check(pdf):
    with Path(pdf).open("rb") as stream:
        digest = hashlib.sha256()
        for block in iter(lambda: stream.read(262144), b""):
            digest.update(block)
    assert digest.hexdigest() == "3a1c7d401729f54d57000d32cbc72306579dfd3471d860a4297b3f81eea0d9bf"
    with fitz.open(pdf) as doc:
        pages = [" ".join(page.get_text().split()) for page in doc]
        assert len(pages) == 5 and "arXiv:2601.12591v1" in pages[0]
    assert 'Huawei, Netherlands' in pages[0]
    assert 'IEMOCAP (4cl/en) .353 .345 .600 .606' in pages[3] and 'UAR (.600 vs .606)' in pages[3]
    with fitz.open(pdf) as doc: words=doc[3].get_text('words')
    for start,diag,target in [(330,[609,764,845,891],'0.603'),(460,[755,825,733,881],'0.606')]:
        rows=[]
        for yc in [95,119,143,167]:
            row=[int(s) for x,y,_,_,s,*rest in sorted(words) if start<x<start+98 and abs(y-yc)<5 and s.isdigit()]
            assert len(row)==4
            rows.append(row)
        assert list(map(sum,rows))==[1708,1636,1103,1084]
        assert [r[i]for i,r in enumerate(rows)]==diag
        result=sum(D(r[i])/sum(r)for i,r in enumerate(rows))/4
        assert result.quantize(D('0.001'))==D(target)
        print(rows,result)

    p = pages[3]
    assert 'FAU Aibo (2cl/de) .500 .470 526 .555' in p
    assert 'ALC (2cl/de) .511 .473 .537 .541' in p
    assert p.count('underline represents the second best') == 2
    with fitz.open(pdf) as doc:
        lines = [s['rect'] for s in doc[3].get_drawings() if 10<s['rect'].width<20 and s['rect'].height<1]
    def under(t):
        x,y,x1,y1 = next(a[:4] for a in words if a[4]==t and a[0]<300)
        return any(abs(a-x)<1 and abs(b-y1)<1.5 and abs(c-x1)<1 for a,b,c,_ in lines)
    for scores,marked,second in [(['.511','.473','.537','.541'],'.511','.537'),
                                 (['.606','.594','.595','.574'],'.594','.595')]:
        assert sorted(scores,key=D)[-2]==second
        assert under(marked) and not under(second)
        print('Underlined',marked,'second',second)
    assert [p.split(m)[1].split()[0] for m in ('Wav2Vec2.0-Emo [4]','Wav2Vec2.0-L [25]','WavLM-L [26]','HuBERT-L [27]')]==['.606','.594','.595','.574']

if __name__ == "__main__":
    paper = Path(__file__).resolve().parents[1] / "papers" / "R260112591.pdf"
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else paper)
