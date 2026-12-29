from pathlib import Path
import hashlib, sys, re
import fitz

def check(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=='d0c4652c03cc3b2a73274b16f35a6e6177b672e45aff68dbdbe843e99bff66dc'
    with fitz.open(path) as pdf:
        pages=[' '.join(p.get_text().split()) for p in pdf]
    assert 'arXiv:2611.04140v1' in pages[0]
    assert 'Huawei Ireland Research Center' in pages[0]
    assert 'SIGIR ’24 LLMs for Recommendation: Past, Present, and Future [12]' in pages[2]
    assert '[12] Jianghao Lin' in pages[3]
    assert '2025. How Can Recommender Systems Benefit from Large Language Models: A Survey. ACM Trans. Inf. Syst.' in pages[3]
    print('SIGIR 2024 tutorial in Table 1, 2025 TOIS survey in reference [12]')


if __name__=='__main__':
    check(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R261104140.pdf')
