"""Rebuild the bilingual file catalogue from the release manifests.
从已发布的目录重建双语清单。默认只读，--write 重建本目录的两份清单。
Python 3.9+ · Standard library only · No network
"""
from collections import Counter, defaultdict
import csv, hashlib, io, json, re, sys
from pathlib import Path

root = Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit('Run without -O / 请关闭 -O')

def load(name):
    return json.loads((root/name).read_text(encoding='utf-8-sig'))

def sheet(name):
    with (root/name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.reader(f))[1:]

def hashfile(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda: f.read(262144), b''):
            h.update(b)
    return h.hexdigest()

def safe(cell):
    s = str(cell).strip()
    return "'" + s if s.startswith(('=', '+', '-', '@')) else s

def rows():
    for group, name in [('出版记录 / Publication index','2026.csv'), ('单列版本 / Separate versions','2026-versions.csv')]:
        for r in sheet(name):
            venue, label, title, tier, z, e, zh, pdf, check, source, ident = r[:11]
            en = r[11] if len(r)>11 else zh.replace('.zh.', '.en.')
            cat = group
            if venue.startswith('IEEE8023-WorkingGroup'):
                cat = '工作组文件 / Working group record'
            elif venue.startswith('IEEE8023-Presentations'):
                cat = '技术报告 / Technical presentation'
            elif venue.startswith('HuaweiTech'):
                cat = '企业期刊 / Corporate publication'
            yield ident, [cat, venue, label, title, int(tier), z, e, zh, en, pdf, check, source, r[12] if len(r)>12 else '']
    prefix = 'CVPRF-2026/'
    for v in load(prefix+'manifest.json'):
        if v['code']=='F013':
            continue
        yield v['sha256'], ['作者稿 / Author manuscript','CVPRF-2026', v['code'],v['title'],v['tier'],v['zh'],v['en'],prefix+v['report'],prefix+v['report'],prefix+v['file'],prefix+'recalculate.py',v['url'],v['version']]
    for d in ('arXiv-2025','arXiv-2026','ICLR-2027-AuthorVersions'):
        pr = d + '/'
        for x in load(pr+'manifest.json'):
            yield x['sha256'], ['作者稿 / Author manuscript', d, x['id'], x['title'], x['tier'], x['zh']['heading'], x['en']['heading'], pr+x['review'], pr+x['review'], pr+x['paper'], pr+x['check'], x['record'], x['version']]

def assemble(deep=False):
    by = defaultdict(list)
    docs = {}
    def addfile(path, expected):
        assert path not in docs and re.fullmatch('[0-9a-f]{64}',expected), path
        p = root / path
        assert p.is_file() and p.resolve().is_relative_to(root.resolve()), path
        assert p.suffix == '.pdf'
        if deep:
            assert hashfile(p)==expected, path
        docs[path] = expected
    for digest, data in rows():
        for link in data[7:11]:
            p = root/link
            assert p.is_file() and p.resolve().is_relative_to(root.resolve()), link
        addfile(data[9],digest)
        assert data[4] in (1,2,3) and data[11].startswith(('https://','http://')), data
        by[digest].append(data)
    ic = {r[13]:r for r in sheet('2027.csv')}
    assert len(ic)==len(sheet('2027.csv')) and set(ic)<=set(by)
    for h,r in ic.items():
        assert any([x[7],x[9],x[10]]==r[9:12] and x[4]==len(r[6]) for x in by[h]),r[0]
    duplicates = {tuple(sorted(x[2] for x in group)) for group in by.values() if len(group)>1}
    assert duplicates == {('F003','R260411144'),('F010','R260410436'),('R260717473','S10')}, duplicates
    extras=[]
    for x in load('IEEE8023-WorkingGroup-2026/cases.json'):
        for y in x['versions']:
            path='IEEE8023-WorkingGroup-2026/papers/'+y['local']
            if path in docs:
                assert docs[path]==y['sha256']
            else:
                extras.append(('同组修订 / Revision',path,y['sha256'],y['source']))
    for x in load('ICML-2026/manifest.json'):
        if x['kind']=='discussion':
            extras.append(('猜想讨论 / Conjecture discussion','ICML-2026/'+x['local_pdf'],x['sha256'],x['landing']))
    text=(root/'CVPRF-2026/reports/F013.md').read_text(encoding='utf-8-sig')
    proof=next(line for line in text.splitlines() if '2506.17697v3' in line and 'SHA-256' in line)
    extras.append(('证明出处 / Proof source','CVPRF-2026/papers/F013-proof.pdf',re.search('[a-f0-9]{64}',proof)[0],'https://arxiv.org/pdf/2506.17697v3'))
    for _,pdf,h,_ in extras:
        addfile(pdf,h)
        assert h not in by
    packages={path.split('/')[0] for path in docs}
    actual={p.relative_to(root).as_posix() for d in packages for name in ('papers','originals') for p in (root/d/name).rglob('*.pdf')}
    assert actual==set(docs),sorted(actual^set(docs))
    top=['类别 / Scope','分组 / Group','编号 / ID','题名 / Title','层级 / Tier','核实的问题','Verified finding','中文报告 / Chinese','英文报告 / English','完整原件 / PDF','核验 / Verification','来源 / Source','版本 / Version','SHA-256','ICLR 2027 作者说明','ICLR 2027 author status','说明来源 / Statement','同版编号 / Same file ID','另次核验 / Further report','另次核验代码 / Further check','补充核验','Additional finding']
    result=[top]
    for h,items in by.items():
        # The preprint report also links to both sets of evidence.
        items.sort(key=lambda x: (not x[1].startswith('arXiv-'), x[1],x[2]))
        primary=items[0]
        assert len(items)<=2 and len({x[4] for x in items})==1
        if len(items)==2:
            x=items[1]
            further=[x[1]+'/'+x[2],x[7],x[10],x[5],x[6]]
            assert x[7] in (root/primary[7]).read_text(encoding='utf-8-sig')
        else:
            further=['']*5
        note=ic[h][1:3]+[ic[h][14]] if h in ic else ['']*3
        result.append(list(map(safe,primary+[h]+note+further)))
    result[1:]=sorted(result[1:], key=lambda r:(not r[14],r[14],int(r[4]),r[0],r[1],r[2]))
    assert len({r[13] for r in result[1:]})==len(result)-1 and all(len(r)==len(top) for r in result)
    return result,extras,docs,ic

def render(deep):
    result, extras, docs, ic = assemble(deep)
    buf = io.StringIO()
    csv.writer(buf,lineterminator='\n').writerows(result)
    ms = sheet('ICLR-2027-AuthorVersions/reviewed.csv')
    assert len({r[12] for r in ms})==len(ms)
    assert {r[12] for r in ms if r[18]}==set(ic)
    lines=['# 按原件查报告 / Find a review by PDF',
        '[ICLR 2027 逐篇核查 / Reviews](2027.md) · [覆盖范围 / Coverage](ICLR-2027-AuthorVersions/reviewed.csv) · [跨年总表 / Catalogue](catalog.csv) · [首页 / Home](README.md)',
        f'ICLR 2027 目前查到 {len(ms)} 份有华为署名、作者明确说明会议关系的稿件，其中 {len(ic)} 份有可定位的问题。投稿和录用自述在表中分列。会议正式版本仍需单独核对。',
        f'For ICLR 2027, {len(ms)} public manuscripts list a Huawei affiliation and specify the conference connection. We documented issues in {len(ic)}. The table distinguishes author reports of submission and acceptance. The proceedings version requires a separate check.',
        '## 怎么查 / Using the catalogue',
        f'[总表](catalog.csv)把 ICLR 2027 放在最前面。可按题名、编号或 SHA-256 查找原文、双语报告、复算方法和来源。每个文件只占一行，合计 {len(result)-1} 个核查对象。相同研究的不同版本可能各占一行。工作组材料单列。此表不能用来推算问题率或认定学术不端。',
        f'[Search](catalog.csv) by title, ID or SHA-256 for the PDF, report in both languages, checks and sources. ICLR 2027 appears first. The {len(result)-1} entries count distinct files selected for review with a documented finding. Different versions of one work can occupy several rows. Working group records are marked separately. This table cannot establish a prevalence rate or misconduct.',
        '## 同一文件的补充核查 / Additional checks on the same files',
        '两个索引收录的原文件逐字节相同。下表保留分别发现的问题和原始核查路径。 / Each pair shares one PDF. Both sets of checks remain available.']
    lines.append('| 稿件 / File | 合并入口 / Review | 另次核验 / Further evidence |\n|---|---|---|\n'+'\n'.join(
        f'| [{r[2]}]({r[9]}) | [{r[5]}]({r[7]})<br>{r[6]} | [{r[20]}]({r[18]})<br>{r[21]} |' for r in result[1:] if r[17]))
    c=Counter(r[0] for r in result[1:])
    lines+=['## 文件范围 / Which files are counted',
        '| 类别 / Scope | 原件 / Files |\n|---|---:|\n'+'\n'.join(f'| {t} | {v} |' for t,v in sorted(c.items())),
        '在同版重合时，总表以合并了交叉核验的作者稿为入口。2026 年会议、期刊及其他版本的原有分组保留各自口径。 / For overlaps, the catalogue uses the author manuscript review with links to the other checks. Venue and version indexes retain their own scope.',
        f'各组 papers 和 originals 目录共 {len(docs)} 条 PDF 路径，按文件内容去重为 {len(set(docs.values()))} 份。下列 {len(extras)} 份不另计一项，包括同组修订、证明出处和对猜想的讨论。猜想遇到反例不等于论文有误。',
        f'The papers and originals directories contain {len(docs)} paths and {len(set(docs.values()))} distinct PDFs. The {len(extras)} items below are retained as revisions, proof sources or discussions. A counterexample to a conjecture alone does not count as a paper error.',
        '| 用途 / Use | 存档 / Archive | 来源 / Source |\n|---|---|---|\n'+'\n'.join(f'| {why} | [{Path(path).name}]({path}) | [原始记录 / Record]({source}) |' for why,path,_,source in extras),
        '下载完整仓库后，在根目录运行 `python verify_catalog.py`。脚本会复核各原件的 SHA-256、报告路径和版本合并关系。每篇的具体复算方法见总表的核验列。',
        'Run `python verify_catalog.py` from the repository root after downloading the full archive. It checks the PDF digests, local report paths and duplicate grouping. The Verification column links to the individual checks.']
    return {'catalog.csv':'\ufeff'+buf.getvalue(),'catalog.md':'\n\n'.join(lines)+'\n'},len(result)-1,len(docs)

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--write'],['--write','--index-only'])
    out,n,m=render('--index-only' not in sys.argv)
    for name,content in out.items():
        path=root/name
        if '--write' in sys.argv:
            path.write_bytes(content.encode('utf-8'))
        assert path.read_text(encoding='utf-8')==content,name
    print('报告入口 / Review entries',n,'PDF paths',m,'SHA-256',('--index-only' not in sys.argv))
