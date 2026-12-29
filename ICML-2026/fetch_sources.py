"""Recheck remote bytes or inspect pinned source text. No third-party code is executed."""
import argparse,csv,json,hashlib,sys
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.parse import urlsplit

ROOT=Path(__file__).resolve().parent

def fetch(url):
    parts=urlsplit(url)
    if parts.scheme!='https' or parts.hostname not in ('raw.githubusercontent.com','huggingface.co','arxiv.org','www.huawei.com','stability.ai','proceedings.neurips.cc'):
        raise ValueError('Unexpected URL '+url)
    request=Request(url,headers={'User-Agent':'PublicScholarshipReview/1.0 (public paper verification)'})
    with urlopen(request,timeout=45) as res:
        data=res.read(64*1024*1024+1)
        if len(data)>64*1024*1024:
            raise RuntimeError('File larger than expected')
        return data

def check_snippets(n,name,data):
    # Compare strings without importing or evaluating downloaded source.
    tests={
      'zhang26hm-qdit4sr_quantization_allocation.py.txt':['while current < budget:', 'current += parameters[index]', 'bits[index] += 1'],
      'liu26eh-basicsr_archs_quant_arch.py.txt':['input = (input - lb)/s','input = input * s + lb'],
      '151-README.md.txt':['283,648','1,050,112'],
      '477-train_remain_length_reg_auto_layer.py.txt':['Ridge(alpha=float(aa)'],
      '158-README.md.txt':['--nproc_per_node=8 train.py config/headnorm.py'],
      '158-headnorm.py.txt':['gradient_accumulation_steps = 5'],
      '158-train.py.txt':['assert gradient_accumulation_steps % ddp_world_size == 0'],
      '478-evaluator.py.txt':['elif metric_name == "codevqa":','if xml_path.exists():'],
      '478-metrics.py.txt':['execution_success=False','if not generated_xml or not generated_xml.strip():'],
      '480-apps_plots_finetuning.py.txt':['np.mean(mean_linear_probing)','np.mean(mean_acc[trainable_component])','91.95','65.43','88.33'],
      '189-vllm-0.6.3.post1_vllm_entrypoints_controller_scheduler.py.txt':['1/(2**i)','self.cur_window_id-delta','self.weights[delta]'],
      '164-config_sd3m_thurstone-12layer.yaml.txt':['stable-diffusion-3.5-medium'],
      '164-config_zimage_thurstone-16layer.yaml.txt':['Tongyi-MAI/Z-Image-Turbo'],
      '190-scripts_eval_llada1.5_gsm8k.sh.txt':['commit_thres=0.70','draft_thres=0.98','max_window_size=128'],
      'u12-code_circle_rope.py.txt':['(theta_orig - theta_min) / theta_range * (2 * math.pi)'],
    }
    if name in tests:
        text=data.decode('utf8')
        for marker in tests[name]:
            if marker not in text:
                raise ValueError('Missing text for '+n+': '+marker)
        print('  Checked',len(tests[name]),'source strings')
    if n=='222':
        config=json.loads(data)
        observed=tuple(config[k] for k in ('hidden_size','intermediate_size','num_hidden_layers','num_attention_heads','num_key_value_heads','vocab_size','tie_word_embeddings'))
        expected=(896,4864,24,14,2,151936,True) if '0.5' in name else (1536,8960,28,12,2,151936,True)
        if observed!=expected:
            raise ValueError(('Config differs',observed))
        print('  Checked dimensions',observed)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ids',nargs='+',help='Report IDs, e.g. 189 480')
    parser.add_argument('--external',action='store_true',help='Check supporting links instead of paper PDFs')
    parser.add_argument('--save',type=Path,help='Optional empty or existing directory. Refuse to overwrite different bytes.')
    args=parser.parse_args()
    if args.external:
        rows=list(csv.DictReader((ROOT/'upstream.csv').open(encoding='utf-8-sig')))
    else:
        rows=[dict(id=r['id'],url=r['pdf_url'],sha256=r['sha256'],name=r['id']+'.pdf') for r in json.loads((ROOT/'manifest.json').read_text('utf8')) if r['local_pdf']]
    seen=set()
    errors=[]
    for n in args.ids:
        items=[x for x in rows if x['id']==n]
        if not items:
            errors.append(n+' has no matching downloadable source')
        for row in items:
            try:
                url,name=row['url'],row['name']
                if (n,url) in seen:
                    continue
                seen.add((n,url))
                print(n,url)
                data=fetch(url)
                h=hashlib.sha256(data).hexdigest()
                if h!=row['sha256']:
                    raise ValueError('Different bytes. Current SHA-256 '+h)
                print('  SHA-256 matched')
                if args.external:
                    check_snippets(n,name,data)
                if args.save:
                    args.save.mkdir(parents=True,exist_ok=True)
                    path=args.save/Path(name).name
                    if not path.exists():
                        with path.open('xb') as out:
                            out.write(data)
                    elif path.read_bytes()!=data:
                        raise FileExistsError(str(path))
            except Exception as err:
                errors.append(n+' '+str(err))
    if errors:
        raise SystemExit('\n'.join(errors))
if __name__=='__main__':
    main()
