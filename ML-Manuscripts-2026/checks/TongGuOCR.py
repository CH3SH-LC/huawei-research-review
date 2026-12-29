# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'TongGuOCR.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='c7ba284146c26cbcc8b7f14b1d9f91806487bc53f13fb75a2c1b4e3ec38ea6d7'
print('TongGuOCR PDF verified')
# Manual transcription. Normalize punctuation and spacing in matching names.
shared={'Qwen3.7-Plus','HunyuanOCR','PaddleOCR-VL-1.5','GLM-OCR'}
prose=shared|{'GPT-5.5'}
figure=shared|{'Gemini 3.1 Pro'}
print('prose only',prose-figure,'figure only',figure-prose)
assert len(prose)==len(figure)==5 and len(prose & figure)==4
