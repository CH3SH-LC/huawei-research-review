"""核对 ICLR 2027 索引、手稿、计算和截图。Check the ICLR 2027 indexes, PDFs, scripts and page images."""
import argparse
from collections import defaultdict, Counter
import csv
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PATH = 'https://github.com/CH3SH-LC/huawei-research-review/blob/main/'
GROUPS = (HERE.name, 'arXiv-2026', 'arXiv-2025')

def rows(name):
    with (HERE / (name + '.csv')).open('r', encoding='utf-8-sig', newline='') as stream:
        return list(csv.reader(stream))[1:]

def unique(name, key=0):
    data = rows(name)
    result = {r[key]: r for r in data}
    if not data or len(data) != len(result):
        raise ValueError(name)
    return result

def run():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--images', action='store_true', help='逐像素比对截图 / Compare rendered pixels')
    opt = cli.parse_args()
    if not __debug__:
        raise RuntimeError('请启用断言 / Enable assertions')
    reviewed = unique('reviewed')
    statements = unique('venue-evidence')
    direct = unique('direct-sources')
    versions = unique('editions')
    reports = unique('../2027')
    findings = unique('findings')
    assert set(direct) <= set(reviewed) == set(statements) == set(versions)
    assert set(reports) == {v for v, x in reviewed.items() if x[15]}
    assert len({x[12] for x in reviewed.values()}) == len(reviewed)
    for v, item in reviewed.items():
        assert re.fullmatch(r'\d{4}\.\d{5}v\d+', v), v
        assert statements[v][18] == item[12] == versions[v][9], v
        assert (v in direct) == (statements[v][14] == '是 / Yes'), v
        if v in direct:
            assert statements[v] == direct[v], v
        assert item[15] == statements[v][15], v
        if v not in reports:
            assert not any(item[18:20]), v
    tasks = defaultdict(list)
    tiers = defaultdict(list)
    strict = defaultdict(list)
    for v, r in reports.items():
        k = 'R' + v.split('v')[0].replace('.', '')
        folder = r[9].split('/')[0]
        assert folder in GROUPS and r[13] == reviewed[v][12]
        assert r[6] == reviewed[v][15] and r[5] == reviewed[v][1]
        for loc, sub, ext in zip(r[9:12], ('reports', 'papers', 'checks'), ('.md', '.pdf', '.py')):
            assert loc == folder + '/' + sub + '/' + k + ext
            assert (ROOT / loc).is_file()
        tasks[folder].append(k)
    for i, f in findings.items():
        v = f[1]
        r = reports[v]
        assert i.split('-')[0] == Path(r[9]).stem and r[13] == f[18]
        assert f[13] == PATH + r[9] and f[15] == PATH + r[11]
        pages = [int(x) for x in f[12].split(' / ')]
        assert f[14] == PATH + r[10] + '#page=' + str(pages[0])
        assert all(1 <= x <= int(reviewed[v][3]) for x in pages)
        assert f[5] in ('I', 'II', 'III')
        assert all(f[6:12])
        tiers[v].append(f[5])
        if f[7] != 'Assumption-dependent':
            strict[v].append(f[5])
    assert set(tiers) == set(reports) == set(strict)
    assert all(min(t, key=len) == reports[v][6] for v, t in tiers.items())
    print('版本、报告、发现组 / Versions, reports, groups', len(reviewed), len(reports), len(findings))
    print('剔除额外假设后 / Excluding assumption-dependent checks', dict(Counter(min(t, key=len) for t in strict.values())))
    for folder, ids in sorted(tasks.items()):
        cmd = [sys.executable, '-B', '-X', 'utf8', str(ROOT / folder / 'verify.py')]
        if opt.images:
            cmd.append('--images')
        subprocess.run(cmd + sorted(ids), check=True)
    print('核对完成 / Completed', sum(map(len, tasks.values())))

if __name__ == '__main__':
    run()
