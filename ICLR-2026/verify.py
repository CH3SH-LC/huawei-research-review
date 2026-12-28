"""ICLR 2026 | 双语复核档案的离线核验 / Verify the bilingual archive.

Python 3.10+, PyMuPDF. Run without -O. Use --pdf-dir FOLDER for copies
named by review ID (e.g. 484.pdf). No network access.
仅校验原件、分组、文件和下列明示的计算。判断署名与影响还须看论文。
The calculations test published values. They cannot identify the cause of a
discrepancy or replace review of author affiliations and scope.
"""
import argparse, base64, csv, hashlib, json, re, textwrap, types, io
from collections import Counter
from decimal import Decimal as D
from functools import lru_cache
from itertools import product, combinations
from pathlib import Path
import fitz

if not __debug__:
    raise RuntimeError("Run without -O / 请勿关闭断言")
HERE=Path(__file__).resolve().parent
def digest(b): return hashlib.sha256(b).hexdigest()
def avg(v): return sum(v)/len(v)
def csvdata(rows):
    buf=io.StringIO(newline='')
    csv.writer(buf,lineterminator='\r\n').writerows(rows)
    return buf.getvalue().encode('utf-8-sig')
def record(n,filename,rows):
    f=OUT/str(n)/filename
    if EXPORT:
        f.parent.mkdir(exist_ok=True,parents=True)
        f.write_bytes(csvdata(rows))
    else:
        assert f.read_bytes()==csvdata(rows),f
    print(n,filename,'rows / 行',len(rows)-1)
def page(n,j):
    with fitz.open(PDFS[n]) as pdf:
        return re.sub(r'\s+',' ',pdf[j-1].get_text().replace('\xad',''))
def archive(pdfdir,package_only=False):
    """Verify all 90 records. Manual reasoning is documented in each report.
    校验全部 90 项的文件和交叉引用。逐项推理见各篇报告。
    """
    manifest=json.loads((HERE/'manifest.json').read_text('utf-8'))
    assert len(manifest)==90
    assert all(len({x[k] for x in manifest})==90 for k in ('n','uid','hash','url','proceedings','title'))
    counts=Counter(x['tier'] for x in manifest)
    assert counts=={1:4,2:81,3:5},counts
    ids={x['n'] for x in manifest}
    for suffix in ['html','md']:
        assert {int(p.stem) for p in (HERE/'reports').glob('*.'+suffix)}==ids
    def table(name):
        with (HERE/name).open(encoding='utf-8-sig',newline='') as f:
            data=list(csv.reader(f))
        assert len(data)==91 and all(len(r)==len(data[0]) for r in data)
        assert {int(r[0]) for r in data[1:]}==ids
        return {int(r[0]):r for r in data[1:]}
    articles=table('confirmed.csv')
    sources=table('sources.csv')
    snippets=pages=size=worksheets=0
    index=(HERE/'index.html').read_text('utf8')
    en=(HERE/'index.en.md').read_text('utf8')
    zh=(HERE/'README.md').read_text('utf8')
    for r in manifest:
        n=r['n']
        a=articles[n]
        b=sources[n]
        assert [a[1],a[2],int(a[3])]==[r['uid'],r['title'],r['tier']],n
        assert a[7]=={1:'Yes',2:'Not established',3:'None shown'}[r['tier']] and a[9]=='Yes',n
        assert r['file']==f'papers/{n}.pdf' and r['report']==f'reports/{n}.html' and r['markdown']==f'reports/{n}.md'
        assert a[22:29]==[r['markdown'],r['url'],r['proceedings'],r['file'],str(r['pages']),r['hash'],r['retrieved_utc']],n
        assert b[1:]==[r['title'],' | '.join(r['authors']),r['proceedings'],r['url'],r['file'],str(r['pages']),str(r['bytes']),r['hash'],r['retrieved_utc'],r['markdown'],a[30]],n
        report=(HERE/r['report']).read_text('utf8')
        text=(HERE/r['markdown']).read_text('utf8')
        assert r['report'] in index and r['markdown'] in en and r['markdown'] in zh
        for key in ('url','proceedings','hash','file'):
            assert r[key] in report and r[key] in text,(n,key)
        for label,url in r['additional_sources']:
            assert url in text and url.replace('&','&amp;') in report,(n,url)
        assert r['clips'] and 0<r['pg']<=r['pages']
        for c in r['clips']:
            assert 1<=c['page']<=r['pages'] and c['file'] in report and c['file'] in text
            assert digest((HERE/c['file']).read_bytes())==c['sha256'],c['file']
            snippets+=1
        for f in r['sheets']:
            assert f in report and f in text and (HERE/f).is_file(),f
            worksheets+=1
        if package_only:
            continue
        p=pdfdir/f'{n}.pdf' if pdfdir else HERE/r['file']
        assert p.stat().st_size==r['bytes'] and digest(p.read_bytes())==r['hash'],p
        size+=p.stat().st_size
        PDFS[n]=p
        with fitz.open(p) as paper:
            assert not paper.needs_pass and len(paper)==r['pages']
            pages+=len(paper)
            # A sanity check only. The reports document the author-to-institution mapping.
            # 关键词仅用于防止文件错配，作者与单位的对应关系见逐篇报告。
            assert 'huawei' in re.sub('[^a-z]','',paper[0].get_text().lower()),n
    assert snippets==188 and worksheets==35
    assert sum(len(x['additional_sources']) for x in manifest)==26
    assert len(list((HERE/'evidence').glob('*/*.csv')))==35
    if not package_only:
        assert pages==2545 and size==662443788
        print('Original PDFs / 论文原件',len(PDFS),'pages / 页',pages,'bytes / 字节',size)
    for tag,length in [('summary',2),('reports-zh',94),('reports-en',94)]:
        with fitz.open(HERE/(tag+'.pdf')) as book:
            assert len(book)==length
            if length==94:
                for i,r in enumerate(manifest):
                    text=book[4+i].get_text()
                    assert r['uid'] in text and r['hash'] in re.sub(r'\s+','',text)
    third_party=json.loads((HERE/'upstream/files.json').read_text('utf8'))
    assert len(third_party)==15 and sum(bool(x['archived']) for x in third_party)==10
    for x in third_party:
        if x['archived']:
            assert digest((HERE/x['archived']).read_bytes())==x['sha256']
    checked=set()
    for line in (HERE/'SHA256SUMS.txt').read_text('utf8').splitlines():
        h,f=line.split('  ',1)
        assert re.fullmatch(r'[a-f0-9]{64}',h) and f not in checked
        checked.add(f)
        if f.startswith('papers/') and f.endswith('.pdf'):
            assert h==articles[int(Path(f).stem)][27],f
            continue  # Verified above unless --package-only was chosen.
        assert digest((HERE/f).read_bytes())==h,f
    must_have={'manifest.json','confirmed.csv','sources.csv','verify.py','fetch_sources.py',
               'index.html','README.md','index.en.md','reports-en.pdf','reports-zh.pdf','summary.pdf',
               'upstream/files.json','VERIFY.md','style.css','ui.js','requirements.txt'}
    for r in manifest:
        must_have.update([r['file'],r['markdown'],r['report'],*r['sheets']])
        must_have.update(c['file'] for c in r['clips'])
    must_have.update(x['archived'] for x in third_party if x['archived'])
    assert must_have<=checked,sorted(must_have-checked)
    print('Tiers / 各级',[counts[j] for j in range(1,4)],'excerpts / 截图',snippets,'worksheets / 复算表',worksheets)


def circuits():
    s=page(272,8)
    assert '6.95% reduction in circuit size' in page(272,1)
    assert '6.95% in size and depth' in page(272,9)
    assert 'node number (size)' in s and 'level (depth)' in s
    before=re.findall(r'Default\(Mfs2\) ([\d.]+) NA ([\d.]+) NA ([\d.]+) NA ([\d.]+) NA',s)
    after=re.findall(r'2HIS-Mfs2 \(0\.3, Ours\) ((?:[\d.]+ ){7}[\d.]+)',s)
    assert len(before)==len(after)==3
    rows=[['Circuit / 电路','Metric / 指标','Default / 基线','Ours / 方法','Printed reduction % / 所列降幅','Recomputed % / 复算降幅','Default s / 基线秒','Ours s / 方法秒','Printed time reduction % / 所列耗时降幅','Recomputed % / 复算耗时降幅']]
    for i,name in enumerate(['Hyp','Square','Multiplier','DesPerf','Ethernet','Conmax']):
        j,k=divmod(i,2)
        x,t=map(D,before[j][2*k:2*k+2])
        y,p,u,q=map(D,after[j].split()[4*k:4*k+4])
        rows.append([name,'Depth / 深度' if not i else 'Nodes / 节点',x,y,p,round(100*(x-y)/x,6),t,u,q,round(100*(t-u)/t,6)])
    assert [x[4] for x in rows[1:]]==list(map(D,'30.23 2.60 1.77 2.43 0.93 3.75'.split()))
    five=avg([x[4] for x in rows[2:]])
    six=avg([x[4] for x in rows[1:]])
    time=avg([x[8] for x in rows[1:]])
    pooled=100*(1-sum(x[7] for x in rows[1:])/sum(x[6] for x in rows[1:]))
    assert five==D('2.296') and round(six,2)==D('6.95') and round(time,2)==D('27.22') and round(pooled,2)==D('38.60')
    print('272 nodes (5), mixed (6), time (6), time pooled / 节点、混合、耗时等权、总耗时 %',five,six,time,pooled)
    record(272,'circuits.csv',rows)

def signals():
    s=page(358,7)
    assert 'surpasses all baseline models' in page(358,16)
    assert 'solely on the 14B model' in page(358,8) and 'set the global value' in page(358,9)
    names=['StrategyQA','CommonsenseQA','TruthfulQA','GSM8K','MATH-500']
    rr=re.findall(r'Qwen2\.5-(0\.5|7|14)B-Ins ((?:0\.\d+ ){4}0\.\d+)',s)
    sizes=['0.5','7','14']
    assert [a for a,b in rr]==sizes*3+sizes[1:]+sizes
    v=[list(map(D,z.split())) for m,z in rr]
    rows=[['Qwen2.5','Task / 任务','Page / 页','Table / 表','Original T1 / 表1原模型','CoT SFT','Long Thinking SFT','Long Thinking Distill','DS-R1 T1 / 表1主结果','Original T15/16/3 / 对照表原模型','Golden / 参考信号','Predictor / 预测信号','Gap pp / 差距百分点','Best baseline / 最高基线','Predictor minus best pp / 预测减最高基线百分点']]
    for i,(pg,tab) in enumerate([(19,15),(20,16),(9,3)]):
        s=page(358,pg).split('w/ Golden Signals w/ Signal Predictor w/ Random Signals Summaries Only ')[1]
        sub=re.findall(r'(StrategyQA|CommonsenseQA|TruthfulQA|GSM8K|MATH-500) (0\.\d+) (0\.\d+) (0\.\d+) (0\.\d+) (0\.\d+)',s)[:5]
        assert [a[0] for a in sub]==names
        for j,(name,o,g,p,_,__) in enumerate(sub):
            o,g,p=map(D,[o,g,p])
            main=v[11+i][j]
            assert main==g>p
            base=[v[i][j],v[3+i][j],v[6+i][j]]+([v[8+i][j]] if i else [])
            best=max(base)
            assert main>best
            rows.append([sizes[i]+'B',name,pg,tab,*base,*([] if i else ['']),main,o,g,p,100*(g-p),best,100*(p-best)])
    x=rows[1:]
    assert [(r[0],r[1],r[11],r[13]) for r in x if r[-1]<0]==[('7B','GSM8K',D('.873'),D('.887')),('14B','GSM8K',D('.933'),D('.936'))]
    assert [(r[0],r[1]) for r in x if r[4]!=r[9]]==[('0.5B','TruthfulQA')]
    assert (min(r[12] for r in x),max(r[12] for r in x))==(D('.9'),D('3.9'))
    # Use only the original baseline in Table 1. / 原模型统一用表 1。
    means=[100*avg([r[c] for r in x]) for c in [4,8,11]]
    assert [round(z,2) for z in means]==list(map(D,['65.37','79.71','77.37']))
    print('358 original, main, predictor % / 原模型、主表、预测',*means)
    print('358 versus strongest row / 对最强基线',Counter('win' if r[-1]>0 else 'loss' if r[-1]<0 else 'tie' for r in x))
    record(358,'comparison.csv',rows)
def longbench():
    assert 'consistently outperforms CAKE' in page(484,10)
    # Match all 38 rows, each containing 16 task columns plus one average.
    # 第九页，逐行读出 16 个分项与一列平均值。
    rr=re.findall(r'\b(Full|StreamingLLM|H2O|SnapKV|PyramidKV|CAKE|TAPPA) ((?:\d+\.\d{2} ){16}\d+\.\d{2})',page(484,9))
    assert [m for m,_ in rr]==(['Full']+['StreamingLLM','H2O','SnapKV','PyramidKV','CAKE','TAPPA']*3)*2
    v=[list(map(D,s.split())) for m,s in rr]
    means=[sum(a[:-1])/16 for a in v]
    assert sum(abs(m-r[-1])>D('0.01') for r,m in zip(v,means))==8
    for budget,start in [(512,22),(1024,28),(2048,34)]:
        for j in [start,start+3]:
            print('TAPPA, Qwen2.5-7B',budget,rr[j][0],'sum / 合计',sum(v[j][:-1]),'mean / 均分',means[j],'printed / 原表',v[j][-1])
    assert means[22]>means[25] and means[28]<means[31] and means[34]>means[37]
    # For each task, SnapKV is at least the 1:34 blend. Any common
    # nonnegative normalized task weighting must preserve this relation.
    # 分项和均值各留半个末位。这个证据仅检验共同非负权重。
    h,s,p=v[21:24]
    delta=[35*b-a-34*c for a,b,c in zip(h,s,p)]
    print('35 SnapKV - H2O - 34 PyramidKV',*[str(x) for x in delta])
    assert min(delta[:-1])==0 and delta[-1]==D('-0.94')
    assert min(delta[:-1])-delta[-1]>(35+1+34)*D('.01')
    labels=page(484,9).split('Budget Method ')[1].split(' Average')[0].split()
    assert len(labels)==16
    rows=[['Model / 模型','Budget / 预算','Method / 方法',*labels,'Printed / 论文均值','Sum / 和','Mean / 等权均值','Computed minus printed / 复算减原表','Rank / 复算排名']]
    for i,(m,_) in enumerate(rr):
        model,ix=divmod(i,19)
        block=(ix-1)//6
        start=19*model+1+6*block
        rank=1+sum(z>means[i] for z in means[start:start+6]) if ix else ''
        rows.append([['Llama-3.1-8B','Qwen2.5-7B'][model],([512,1024,2048][block] if ix else 'Full'),m,*v[i],sum(v[i][:-1]),means[i],means[i]-v[i][-1],rank])
    assert [rows[i+1][-1] for i in [6,12,18,22,31,34]]==[1]*6
    assert avg([means[3],means[22]])==D('46.718125') and avg([means[6],means[25]])==D('46.4975')
    record(484,'longbench.csv',rows)
    record(484,'weights.csv',[['Task / 任务','H2O','SnapKV','PyramidKV','35 × SnapKV − H2O − 34 × PyramidKV'],*zip(labels+['Printed / 论文均分'],h,s,p,delta)])
def numbers():
    assert '50.10%' in page(133,18)
    a,b=map(D,re.search(r'4:02:51 ([\d.]+).*?3:09:26 ([\d.]+)',page(133,19)).groups())
    print('TrimR, (old-new)/old, (old-new)/new, total time saving %, 降幅、反向增幅、总耗时降幅',100*(a-b)/a,100*(a-b)/b,100*(1-(3*3600+9*60+26)/(4*3600+2*60+51)))
    assert round(100*(a-b)/a,2)==D('33.38') and round(100*(a-b)/b,2)==D('50.10')
    s=page(261,15)
    assert '53.00 40.40 35.80' in s and '42.10 (+7.70)' in s
    print('PPE, Table 9 / 表 9',D('42.10')-D('40.40'))
    vals=re.findall(r'([\d.]+) ([\d.]+) \(([+−-]?[\d.]+)\)',page(261,16).split('Reduction Ratio')[0])
    assert len(vals)==24
    bad=[]
    for a,b,c in vals:
        change=D(b)-D(a)
        if abs(change-D(c.replace('−','-')))>D('.015'):
            bad.append((a,b,c,str(change)))
    print('PPE, Table 10 deviations / 表 10 复算差异',bad)
    assert len(bad)==4
    record(261,'table10.csv',[['Row / 序号','First / 前值','Second / 后值','Printed / 印出差值','Computed / 复算差值','Beyond rounding / 超出舍入容差'],*[[i,a,b,c,D(b)-D(a),int(abs(D(b)-D(a)-D(c.replace('−','-')))>D('.015'))] for i,(a,b,c) in enumerate(vals,1)]])
    assert 'LESS-style 458.48±0.37' in page(485,31)
    assert 'reasoning accuracy' in page(485,32).lower()
    print('PASER 458.48 exceeds 100 / 超出百分制上限')
    assert '224 Olympiad' in page(486,5) and '2.74% improvement' in page(486,8)
    all486=page(486,9)
    for key in ('19.25(+ 5.88)', '21.93(+ 8.56)', '38.50 9.09', '6.95(−2.21)', '16.03 2.29', '9.89(−6.18)'):
        assert key in all486,key
    assert D('21.93')-D('19.25')==D('2.68')
    assert round(100*D('2.68')/D('19.25'),2)==D('13.92')
    assert D('6.95')-D('9.09')==D('-2.14') and D('9.89')-D('16.03')==D('-6.14')
    print('486 deltas in pp / 百分点差',2.68,-2.14,-6.14)
    s=page(486,9).split('MiniF2F-test')[1].split('Goedel-V2-8B')[1].split('ConNF')[0]
    assert s.count('93.33')>=3 and '26.67' in s
    for n in [224,225]:
        possible=[(k,str(round(100*D(k)/n,2))) for k in range(n+1) if round(100*D(k)/n,2) in [D('93.33'),D('26.67')]]
        assert possible==([] if n==224 else [(60,'26.67'),(210,'93.33')])
        print('DRIFT compatible counts / 相容题数',n,possible)
    pg=page(360,25)
    assert 'Table 6: Ablations on Lighting Estimation' in pg and 'As shown in Table 4' in pg
    assert 'w/o Normals 0.067 0.061 0.100 with Normals 0.065 0.058 0.098' in pg
    assert 'Table 4: Quantitative results' in page(360,20)
    print('ComGS: 3/3 errors decrease in Table 6 / 表 6 三项误差都下降')
    assert 'Each frame is partitioned' in page(114,4) and 'Extract patches from first frame' in page(114,15)
def relay(path):
    # The function is run only if the entire file matches the reviewed commit.
    # 只执行与已核版本指纹相同的切块函数，不加载整个仓库。
    b=Path(path).read_bytes()
    if str(path).endswith('.json'):
        obj=json.loads(b)
        b=base64.b64decode(obj['body']) if obj['encoding']=='base64' else obj['body'].encode()
    if digest(b)!='c6dabe3c2ca692b8bce85090a668d2e2c8a75b154c02500b333965f51d418abc':
        raise ValueError('Source version differs / 代码版本不符')
    import torch
    code=textwrap.dedent('\n'.join(b.decode('utf-8-sig').splitlines()[216:235]))
    env={'torch':torch,'__builtins__':{'range':range}}
    exec(compile(code,'RelayFormer.py:217-235','exec'),env)
    fn=env['divide_patches']
    torch.set_num_threads(1)
    for side,patch in [(512,272),(1024,528)]:
        for train in [True,False]:
            args=types.SimpleNamespace(training=train,patch_size=patch,stride=patch-32)
            x=torch.arange(4,dtype=torch.float32).view(4,1,1,1).expand(4,3,side,side).contiguous()
            y=x.clone()
            y[2]=9
            for desc,method,expected in [('Alg. 1',lambda a: fn(args,a[:1]).repeat(4,1,1,1,1),0),('Code',lambda a:fn(args,a),4)]:
                dx=method(x)!=method(y)
                assert tuple(dx.shape)==(4,4,3,patch,patch)
                changed=dx.reshape(16,-1).any(1).sum().item()
                print('RelayFormer',side,'training',train,desc,changed,'/16')
                assert changed==expected

def weights():
    s=page(119,9)
    h,p=([D(y) for y in re.search(m+r' ((?:\d+\.\d ){3}\d+\.\d)',s)[1].split()] for m in ['Hume','PromptStyle'])
    diff=[a-b for a,b in zip(h,p)]
    assert diff[-1]-max(diff[:-1])-D('.20')==D('3.80')
    print('119 gap beyond rounding / 扣除舍入后至少差',D('3.80'))
    s=page(373,8)
    block=[(m,list(map(D,row.split()))) for m,row in re.findall(r'(GPTQ|GPTAQ|Slim-LLM|Quant-dLLM) ((?:\d+\.\d{2} ){7}\d+\.\d{2})',s)]
    assert [i[0] for i in block]==['GPTQ','GPTAQ','Slim-LLM','Quant-dLLM']*5
    a=[avg([x[-1] for m,x in block[k::4]]) for k in range(4)]
    assert a==list(map(D,'35.088 35.460 40.238 51.308'.split()))
    out=[['Model / 模型','GPTQ','GPTAQ','Slim-LLM','Quant-dLLM','1.54 × GPTQ − Slim-LLM']]
    for i,name in enumerate(['LLaDA-8B-Base','LLaDA-8B-Instruct','LLaDA-1.5','Dream-7B-Base','Dream-7B-Instruct']):
        r=[x for m,x in block[4*i:4*i+4]]
        assert all(r[3][j]>max(r[k][j] for k in range(3)) for j in range(7))
        out.append([name,*[x[-1] for x in r],D('1.54')*r[0][-1]-r[2][-1]])
    largest=max(r[-1] for r in out[1:])+D('2.54')*D('.005')
    smallest=D('1.54')*D('36.45')-D('40.95')
    assert largest==D('15.0485')<smallest==D('15.183')
    record(373,'models.csv',out)
def cubes():
    assert 'Algorithm 13 Cube Counting' in page(396,32)
    allfour=list(product([1,2,3],repeat=4))
    ok=[(a,b,c,d) for a,b,c,d in allfour if (max(a,b),max(c,d),max(a,c),max(b,d))==(3,2,3,3)]
    bycols=sum([3,3])+2
    byrows=sum([3,2])+2
    assert len(allfour)==81 and max(bycols,byrows)==8 and min(map(sum,ok))==9
    record(396,'cubes.csv',[['a','b','c','d','Total / 合计','Valid / 满足三视图'],*[[*x,sum(x),int(x in ok)] for x in allfour]])
@lru_cache(None)
def subs(y):
    return Counter(''.join(y[j] for j in pos) for k in range(len(y)+1) for pos in combinations(range(len(y)),k))
def split_count(x,y,v,cut):
    return sum(subs(y[:j])[x[:cut]]*subs(y[j+1:])[x[cut:]] for j,t in enumerate(y) if t==v)
def insertions():
    assert '<BOS> b a a g' in page(1529,5) and 'xt[: i]' in page(1529,6)
    assert [split_count('^bag','^baag','a',k) for k in (1,2)]==[0,1]
    rr=[['Length excluding BOS / 正文长度','Cases / 枚举组数','Mismatch at i / 原切分不符','Mismatch at i+1 / 右移后不符']]
    for m in range(1,7):
        tests=old=fixed=0
        for body in product('ab',repeat=m):
            y='^'+''.join(body)
            for x in list(subs(y)):
                if not x.startswith('^') or len(x)>=len(y):continue
                for i,v in product(range(len(x)),'ab'):
                    direct=subs(y)[x[:i+1]+v+x[i+1:]]
                    tests+=1
                    old+=split_count(x,y,v,i)!=direct
                    fixed+=split_count(x,y,v,i+1)!=direct
        rr.append([m,tests,old,fixed])
    t=[sum(r[i] for r in rr[1:]) for i in (1,2,3)]
    print('1529 tested, printed mismatches, shifted mismatches / 枚举、原切分不符、右移后不符',t)
    assert t==[14756,4856,0]
    record(1529,'insertion.csv',rr)
def moss(also_torch=False):
    # Eq. 1 recurrence vs Theorem 2 and Eq. 10. No FP8 training is simulated.
    # 按式 (1) 检验定理 2 和式 (10)，不模拟完整 FP8 训练。
    from decimal import localcontext
    from fractions import Fraction as F
    assert 'Weight Update Rule' in page(118,3) and 'Theorem 2.' in page(118,6)
    assert 'representable range of FP8' in page(118,7)
    a,b=F(9,10),F(19,20)
    g=F(21,20)
    mhat=(a+g)/(1+a)
    vhat=(b+g*g)/(1+b)
    assert mhat==F(39,38) and vhat==F(821,780)
    assert (1-a*a)**2<1-b*b and mhat**2>vhat
    print('118 exact t=2 ratio squared / 两步更新倍率的平方',mhat**2/vhat)
    rows=[['Step / 步','Gradient / 梯度','m','v','m²/v','|Update|/η / 更新倍率','Eq. 8 bound / 定理上界倍率','Weight / 权重','Eq. 10 range / 预测范围上端','Above step bound / 超单步界','Above range / 超范围']]
    robust=[['ε','Weight decay / 权重衰减','Step / 步','|Update|/η / 更新倍率','Eq. 8 bound / 上界倍率','Weight / 权重','Range / 范围上端']]
    if also_torch:
        import torch
        print('PyTorch',torch.__version__)
    with localcontext() as ctx:
        ctx.prec=52
        for decay in (D('0'),D('.01')):
            for eps in (D('1e-8'),D(0)):
                m=v=D(0)
                a,b=D('.9'),D('.95')
                w0=w=D('.01')
                eta=D('.0002')
                err=0
                if also_torch:
                    weight=torch.tensor([float(w0)],dtype=torch.float64,requires_grad=True)
                    opt=torch.optim.AdamW([weight],lr=float(eta),betas=(float(a),float(b)),eps=float(eps),weight_decay=float(decay),foreach=False)
                # Scalar loss −(t/100)w gives gradient −t/100.
                # 一维损失 −(t/100)w 的梯度即 −t/100。
                for t in range(1,101):
                    g=-D(t)/100
                    m=a*m+(1-a)*g
                    v=b*v+(1-b)*g*g
                    step=(m/(1-a**t))/((v/(1-b**t)).sqrt()+eps)
                    bound=max(D(1),(1-a**t)/(1-b**t).sqrt())
                    w=w-eta*(step+decay*w)
                    cap=abs(w0)+t*eta
                    if eps and not decay:
                        rows.append([t,g,*[round(x,14) for x in (m,v,m*m/v,abs(step),bound,w)],cap,int(abs(step)>bound),int(abs(w)>cap)])
                    if also_torch:
                        weight.grad=torch.tensor([-t/100],dtype=torch.float64)
                        opt.step()
                        err=max(err,abs(weight.item()-float(w)))
                assert m*m>v and abs(step)>bound and abs(w)>cap+eta
                robust.append([eps,decay,t,round(abs(step),11),round(bound,11),round(w,12),cap])
                if also_torch:
                    print('118 torch maximum difference / 逐步最大差',eps,decay,err)
                    assert err<1e-14
    print('118 step 100 / 第 100 步',*rows[-1])
    record(118,'adam-100.csv',rows)
    record(118,'adam-settings.csv',robust)
def optmerge():
    from fractions import Fraction as F
    assert 'Assumption A.4' in page(452,18) and 'Lemma A.6' in page(452,19) and 'Lemma A.9' in page(452,20)
    eta=F(1,2)
    g1,g2=-1,1
    d1,d2=-eta*g1,-eta*g2
    assert d1*d2<0 and g1*d2==F(1,2)>0
    left=-eta
    right=-eta*F(1,2)-eta**2/2
    assert left<right
    print('452 inner products / 交叉项及内积下界反例',g1*d2,left,right)
def pusa():
    # VBench-I2V / normalisation and weights pinned in report 97.
    # VBench-I2V 的归一化常数与权重见第 97 号报告所指官方代码。
    rows=[['Page / 页','Row / 顺序','Total / 总分','Quality / 质量','I2V','SC','BC','MS','DD','AQ','IQ','I2V-S','I2V-B','CM','Mean from columns / 两列等权','Quality from subscores / 复算质量','I2V from subscores / 复算I2V','Total from subscores / 九项复算总分']]
    bad=[]
    for pg,nrows in [(16,32),(18,46)]:
        raw=re.findall(r'(?<![\d.])(?:\d{1,3}\.\d{2} ){11}\d{1,3}\.\d{2}(?![\d.])',page(97,pg))
        assert len(raw)==nrows
        for k,line in enumerate(raw,1):
            x=list(map(D,line.split()))
            t,q,i,sc,bc,ms,dd,aq,iq,sub,bg,cam=x
            ns=lambda y:(y-D('14.62'))/D('.8538')
            nb=lambda y:(y-D('26.15'))/D('.7385')
            q2=(ns(sc)+nb(bc)+(ms-D('70.60'))/D('.2915')+dd/2+aq+iq)/D('5.5')
            i2=(ns(sub)+nb(bg)+cam/10)/D('2.1')
            val=(q2+i2)/2
            rows.append([pg,k,*x,(q+i)/2,round(q2,7),round(i2,7),round(val,7)])
            if abs(t-(q+i)/2)>D('.01'):
                bad.append([pg,k])
                assert [t,q,i]==list(map(D,['85.98','79.10','93.87']))
                assert round(i2,2)==D('92.87') and round(val,2)==D('85.98')
    assert bad==[[16,8],[16,24]] and rows[8][2:]==rows[24][2:]
    # The larger rounding allowance for a component comes from affine normalization.
    # 检验九个分项传播到总分的最坏舍入误差。
    err_i=D('.005')*(1/D('.8538')+1/D('.7385')+D('.1'))/D('2.1')
    err_q=D('.005')*(1/D('.8538')+1/D('.7385')+1/D('.2915')+D('2.5'))/D('5.5')
    assert abs(rows[8][4]-rows[8][-2])>err_i+D('.005')
    assert abs(rows[8][3]-rows[8][-3])<=err_q+D('.005')
    assert abs(rows[8][2]-rows[8][-1])<=(err_i+err_q)/2+D('.005')
    print('97 conflicting rows, score from subscores / 不相容行、按分项复算',bad,*rows[8][-3:])
    record(97,'vbench.csv',rows)
def supplements():
    """Recalculate checks on the other worksheets / 重做附表中的算术和反例。
    Spreadsheet inputs are transcribed data. This function does not verify
    every transcription. For source evidence see the cited PDF pages.
    这里检查录入后的计算。核对每个输入仍要查所指论文原页。
    """
    from math import exp,log,isclose
    from statistics import stdev,pstdev
    files=set()
    def sheet(n,nm):
        files.add((n,nm))
        with (OUT/str(n)/(nm+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            return list(csv.reader(f))[1:]
    def check(a,b,tol=1e-7):
        assert isclose(float(a),float(b),abs_tol=tol,rel_tol=0),(a,b)
    # Ratios and rounding ranges / 比值和舍入范围
    off=0
    for r in sheet(96,'latency'):
        x,y,z=map(D,r[3:6])
        d=D('.005')
        check(x/y,r[6],.00000051)
        ok=((x-d)/(y+d)<=z+d and (x+d)/(y-d)>=z-d)
        assert str(ok)==r[-1]
        off+=not ok
    assert off==6
    for r in sheet(104,'ablation'):
        x,y=map(D,r[2:4])
        check(100*(y/x-1),r[5])
    for r in sheet(106,'gaps'):
        x,y=map(D,r[3:5])
        check(100*(1-y/x),r[6])
    # A single set of nonnegative weights must work simultaneously across rows.
    # 用线性组合验证共同权重无法同时解释整组均值的证据。
    for n,nm,offset,width,threshold in [(103,'accuracy',1,8,1.3189),(112,'LongBench',1,14,.1423),(116,'fine',2,10,.4188),(116,'transfer',2,11,.0409)]:
        data=sheet(n,nm)
        x=data[:-2]
        assert abs(sum(abs(float(r[-2])) for r in x)-1)<1e-8
        residuals=[]
        for k in range(offset,offset+width):
            res=sum((float(r[k])-float(r[offset+width]))*float(r[-2]) for r in x)
            check(res,data[-1][k])
            residuals.append(res-(.045 if nm=='transfer' and k-offset==8 else 0))
        assert min(residuals)>threshold
        print(n,nm,'certificate minimum / 最小列和',min(residuals))
        if n!=103:
            for r in x:
                check(avg(list(map(D,r[offset:offset+width]))),r[-3])
    for r in sheet(117,'time-cost'):
        times=[D(x) for x in r[2:8] if x]
        check(sum(times),r[8])
        check(avg(times),r[9])
    for r in sheet(118,'GEMM'):check(avg(list(map(D,r[1:8]))),r[8])
    for r in sheet(118,'SNR'):
        a,b,c=map(float,r[1:4])
        check((a*b*c)**(1/3),r[4])
        check((a+b+c)/3,r[5])
    for r in sheet(122,'retention'):
        d,b,m=map(float,r[2:5])
        check(100*(m-b)/d,r[5])
        check(100*(m-b)/b,r[6])
    bad=[]
    for r in sheet(126,'harmonic'):
        x=list(map(D,r[2:5]))
        check(3/sum(1/a for a in x),r[5])
        if 'User' in r[0] and D(r[-1])-D('.005')>D(r[-2]):bad.append(r[1])
    assert bad==['HTML-vision','UI-diffuser']
    for r in sheet(126,'std'):
        check(pstdev(list(map(float,r[1:4]))),r[4])
        check(stdev(list(map(float,r[1:4]))),r[5])
    for r in sheet(128,'counts'):
        check(100*D(r[3])/800,r[4])
        check(abs(D(r[4])-D(r[2])),r[5])
    for r in sheet(155,'table-3'):
        check(D(r[5])-D(r[4]),r[6])
        check(100*(D(r[5])/D(r[4])-1),r[7],.000001)
    signs=Counter()
    for r in sheet(169,'table-1'):
        d=D(r[6])-D(r[5])
        check(d,r[7])
        signs[(d>0)-(d<0)]+=1
    assert signs=={1:39,0:3,-1:6}
    # Harmonic-mean upper bound / 调和平均上界
    bad=set()
    for r in sheet(250,'f1'):
        f,p,q=map(D,r[4:7])
        H=lambda a,b:2*a*b/(a+b) if a+b else 0
        check(H(p,q),r[7])
        d=D('.0005')
        hi=H(min(p+d,D(1)),min(q+d,D(1)))
        check(hi,r[9])
        check(f-d-hi,r[10])
        if f-d>hi:
            assert r[3]=='Best'
            bad.add((r[1],r[2]))
    assert bad=={('WSD','SRCNN'),('WSD','FCVAE'),('Yahoo','FCVAE'),('Yahoo','KAN-AD'),('ECG','FCVAE'),('ECG','DONUT')}
    gov={r[1]:list(map(D,r[3:])) for r in sheet(268,'fig5') if r[0]=='a' and r[2]=='GovReport' and r[4]}
    x,y=gov['LouisKV'],gov['Llama3.1-8B-Instruct']
    assert x[0]>y[0] and x[1]<y[1]
    seen=[]
    for r in sheet(279,'gate'):
        m,d=map(float,r[:2])
        x,y=m+d,m-d
        p=1/(1+exp(-10*(x-y)))
        h=-p*log(p)-(1-p)*log(1-p)
        check(h,r[4])
        err=1/((1+exp(8*(x-.5)))*(1+exp(8*(y-.5))))
        check(err,r[5])
        which='F' if err+.1<.55 else 'R'
        assert which==r[-1]
        seen.append(which)
    assert ''.join(seen)=='RRFRFF'
    cats=sheet(279,'counts')
    assert sum(int(r[1]) for r in cats)==589 and sum(int(r[3]) for r in cats)==375
    # Extract an independent copy of the 10 user rows / 另从表内提取十行
    users=sheet(305,'users')
    s=page(305,8).split('47.80±')[1]
    pairs=re.findall(r'(\d+\.\d+)±\s*(\d+\.\d+) (\d+\.\d+)±\s*(\d+\.\d+)','47.80±'+s)[:10]
    assert len(users)==len(pairs)==10 and '+14.39' in s
    low=[]
    d=D('.005')
    for r,orig in zip(users,pairs):
        a,sa,b,sb=map(D,orig)
        assert [a,b]==list(map(D,r[1:3]))
        check(100*(a/b-1),r[3])
        low.append(100*((a-d)/(b+d)-(sa+d)*(sb+d)/(b-d)**2-1))
    assert round(avg(low),3)==D('15.846')
    assert round(avg([D(r[3]) for r in users]),4)==D('15.9261')
    for r in sheet(316,'weights'):
        for begin,weights,idx in [(2,[64,54,50,40,36,31,19,17],12),(10,[94,217],13)]:
            check(sum(D(r[begin+i])*w for i,w in enumerate(weights))/sum(weights),r[idx])
    raw=page(318,9).split('avg Vanilla CVPR')[1]
    base=list(map(D,raw.split()[1:11]))
    assert base[0]==D('61.9') and base[-1]==D('31.1')
    ratios=sheet(318,'ratios')
    for r in ratios:
        check(avg([100*D(r[k+1])/y for k,y in enumerate(base)]),r[12])
    cert=sheet(318,'certificate')
    assert all(D(r[2])>=0 for r in cert[:-1])
    for k in range(3,13):
        z=sum(D(r[2])*D(r[k]) for r in cert[:-1])
        check(z,cert[-1][k])
        assert z>D('.0509')
    print('Additional worksheets checked / 另核附表',len(files))
def run(torch_check=False):
    supplements()
    pusa()
    moss(torch_check)
    optmerge()
    circuits()
    signals()
    longbench()
    numbers()
    weights()
    cubes()
    insertions()
PDFS={}
EXPORT=False
OUT=HERE/'evidence'
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--package-only',action='store_true',help='Verify supplied files and counts without PDF originals / 仅核验报告包和数量')
    parser.add_argument('--pdf-dir',type=Path,help='Local PDF directory / 可选的论文原件目录')
    parser.add_argument('--relay',type=Path,nargs='?',const=HERE/'upstream/114/models/RelayFormer.py',help='Optional RelayFormer.py at the pinned commit / 可选的指定版本源文件，须安装 PyTorch')
    parser.add_argument('--torch-check',action='store_true',help='Verify 118 with PyTorch / 另用 PyTorch 核对 118')
    args=parser.parse_args()
    archive(args.pdf_dir,args.package_only)
    if args.package_only:
        print("Report package verified. Source PDFs and experiments skipped. / 报告包校验通过，未查原件或重做实验。")
        raise SystemExit(0)
    run(args.torch_check)
    if args.relay: relay(args.relay)
    else: print('Optional RelayFormer run skipped / 未指定 --relay，跳过可选的 RelayFormer 检验')
    print('Completed all requested checks / 已通过所选检验')
