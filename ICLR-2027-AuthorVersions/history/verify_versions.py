"""逐版本检查引用的证据。Compare the cited evidence version by version. No network access."""
from pathlib import Path
from fractions import Fraction as F
import re
import hashlib
import csv
import unicodedata
import fitz

DIR = Path(__file__).resolve().parent
ROOT = DIR.parents[1]
if not __debug__:
    raise RuntimeError("Enable Python assertions")

def index(p):
    with p.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.reader(f))[1:]

def sha(p):
    h = hashlib.sha256()
    with p.open('rb') as raw:
        for block in iter(lambda: raw.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()

def load_text(path):
    with fitz.open(path) as pdf:
        return [''] + [' '.join(unicodedata.normalize('NFKC', p.get_text()).replace('\xad','').split()) for p in pdf]

def possible(n, hundredths_pct):
    # Inclusive rounding interval, in hundredths of one percentage point.
    return [i for i in range(n + 1) if 2*abs(10000*i - n*hundredths_pct) <= n]

def check(number, path, t, cur):
    base, rev = number.split('v')
    alltext = ' '.join(t)
    assert 'huawei' in t[1].casefold() and number in t[1]
    if base == '2606.19939':
        p = 11 if rev == '1' else 8
        assert all(x in t[p] for x in ['39.66','35.00','53.12'])
        assert 'over 7k samples' in t[p-1] and not re.search(r'7[,\s]?644\b', alltext)
        assert '7,644 samples' in cur[18]
        if rev == '2':
            assert 'relation tokens are listed in Tab. 3' in t[4]
            assert 'Figure 3: Examples of different token types' in t[4]
            assert 'Table 3: Quantitative ablation' in t[9]
        else:
            assert 'Table 6: Categories of tokens' in t[21]
    elif base == '2605.29893':
        assert '200 successful trajectories' in t[4]
        assert '1,920 trajectories' not in alltext
        assert '189 trajectories' in cur[4] and '3.40 redundant' in cur[5]
    elif base == '2610.05066':
        assert 'Sun et al., 2025b' in t[1] and 'Sun et al. (2026b)' in t[3]
        assert all(a in t[13] for a in ('GDiffRetro','2501.08001, 2025b','JuDi: Revisiting','2601.04766, 2026b'))
        assert all(t[p].count('DSE RGG Vanilla SFT') == 4 for p in (9,27))
        assert t[9].count('RCG ') == 2
    elif base == '2602.12876':
        assert t[6] == cur[6] and 'Total questions 300' in t[5]
        assert all(x in t[6] for x in ('68.03','39.13','22.90','11.41'))
        for score in (6803,3913,2290,1141):
            assert not possible(300,score)
    elif base == '2607.18060':
        assert 'π0 94.2 61.0 63.5 76.4 79.0 80.1 61.0 85.0 53.6' in t[7]
        assert 'Light Average' in t[7]
        assert 'weighted by their official evaluation' in cur[6]
        assert 'π0 91.3 40.8 63.5 76.4 84.1 80.1 61.0 89.3 69.4' in cur[6]
        before = [610,635,764,790,801,610,850]
        after = [408,635,764,841,801,610,893]
        sizes = [1550,1537,1525,1076,1601,1599,1142]
        assert min(before) - 536 > 1
        assert F(min(before) - 536 - 1, 10) == F('7.3')
        avg = F(sum(s*v for s,v in zip(sizes, after)), 10*sum(sizes))
        assert abs(avg - F('69.4')) < F('0.05')
        print('π0', min(before)/10, '>', 53.6, 'v3', float(avg))
    elif base == '2607.19223':
        assert 'highlighted in bold' in t[7]
        assert '32 2.04× 8.39 1.60× 6.43' in t[7] and '32 2.05× 8.53 1.59× 6.69' in t[7]
        with fitz.open(path) as doc:
            spans = [s for b in doc[6].get_text('dict',flags=0)['blocks'] for l in b.get('lines',[]) for s in l['spans']]
            x,y1,y2 = (240.48,338.24,366.40) if rev == '1' else (239.13,329.33,355.91)
            for y,txt,face in [(y1,'1.60','Regu' if rev=='1' else 'Roma'),(y2,'1.59','Medi' if rev=='1' else 'Bold')]:
                hits = [s for s in spans if abs(s['origin'][0]-x)<.12 and abs(s['origin'][1]-y)<.12 and s['text'].strip()==txt]
                assert len(hits)==1 and face in hits[0]['font']
    elif base == '2609.34971':
        assert 'stay within 0.10 of native' not in alltext
        assert 'stay within 0.10 of native' in cur[7]
        assert 'transaction only, no rejections 1 0.79 0.78 0.46 0.81 0.76 0.08' in t[29]
        assert 'only 0.09 when invalid calls are executed' in t[29]
    elif base == '2609.39494':
        assert 'Teacher coupling α 0, 0.02, 0.05, 0.10, 0.25 5' in t[5]
        assert '2×5×2 = 20' in t[5] and '1200 training runs' in t[5]
        assert 'at the fastest rate all are at or below their untrained accuracy' in t[8]
        assert '0 0.02 0.05 0.1 0.25 0.5' in t[8]
    elif base == '2611.07976':
        assert 'one representative run per benchmark' in t[7] and 'uses seed 42' in t[20]
        assert all(x in t[16] for x in ('without filtering questions','830 questions','824 questions'))
        for v in ('13.8 14.3 12.1 14.7 11.6 10.6 17.2','40.9 41.2 39.5 43.1 37.3 38.9 42.8'):
            assert v in t[7] and v in cur[7]
        for count, scores in ((830,(138,121)),(824,(412,395,389))):
            for s in scores:
                assert all(2*abs(1000*i-s*count)>count for i in range(count+1))
    elif base == '2610.24791':
        assert 'cross-modal metrics (AQ, AVQ)' in t[9] and 'Audio quality (AQ) is scored by UTMOSv2' in t[17]
        assert 'unimodal qualities (VQ, AQ)' not in alltext
        assert 'unimodal qualities (VQ, AQ)' in cur[18]
    elif base == '2511.00602':
        assert '300 problems' in t[8] and 'majority answer' in t[8]
        assert all(a in t[7 if rev=='1' else 8] for a in ('70.82','52.32','42.31'))
        for n in (300,900):
            for score in (7082,5232,4231):
                assert not possible(n, score)
        ex = t[15 if rev=='1' else 16]
        assert '10 new employees every quarter' in ex and 'fixed percentage' in ex and 'Figure 8: A valid' in ex
        assert '<question>' in t[4] and '</problem>' in t[-1]
        assert '77.96' not in alltext and '77.96' in cur[19]
    else:
        raise ValueError(number)

def main():
    current = {x[0]:x for x in index(ROOT / '2027.csv')}
    data = index(DIR / 'versions.csv')
    seen = set()
    compared = 0
    for row in data:
        old, new = row[0], row[1]
        assert new in current and old not in seen
        seen.add(old)
        assert old.split('v')[0] == new.split('v')[0]
        assert int(old.split('v')[1]) < int(new.split('v')[1])
        if not row[10]:
            assert old in ('2511.00602v3','2610.05066v3')
            print('记录项，无本地旧稿 / Record only', old)
            continue
        assert row[10] == 'papers/' + old + '.pdf'
        before = DIR / row[10]
        after = ROOT / current[new][10]
        assert sha(before) == row[11] and sha(after) == current[new][13]
        check(old, before, load_text(before), load_text(after))
        compared += 1
        print('核对通过 / Checked', old, new)
    assert len(seen) == compared + 2
    print('同一版本链的署名稿对照 / Earlier signed PDFs compared', compared)

if __name__ == '__main__':
    main()
