"""Interspeech 2026 · direct arithmetic on printed values."""
from decimal import Decimal as D
import sys

def S002():
    # Figure 3 on p. 4. Order: 0, 1, 2, 3, 4+ pauses.
    for model,values in [('Single REG','5.1 0.6 0.7 4.7 3.8'),('Joint CLS','5.1 0.0 1.4 5.9 7.6')]:
        v=list(map(D,values.split()))
        step=[b-a for a,b in zip(v,v[1:])]
        print(model,'adjacent changes in percentage points:',*step)
        assert step[0]<0
        if model=='Single REG':
            assert step[-1]==D('-0.9')
        else:
            assert all(z>0 for z in step[1:])

def S005():
    # Table 4 on p. 4. Ranking checks only. Inspect the table headings for speaker labels.
    scores={'CosyVoice2':('0.855','3.57'),'CosyVoice3':('0.865','1.97'),
            'Dual-Path':('0.870','2.59'),'Text-Only':('0.859','3.29'),'Emo2emb-Only':('0.867','4.86')}
    best_ecs=max(scores,key=lambda k:D(scores[k][0]))
    best_wer=min(scores,key=lambda k:D(scores[k][1]))
    assert best_ecs=='Dual-Path' and best_wer=='CosyVoice3'
    print('Highest ECS:',best_ecs,'Lowest WER:',best_wer)
    print('No speaker-specific scores supplied in these rows.')

if __name__=='__main__':
    if not __debug__: raise SystemExit('Run without -O.')
    checks={f.__name__:f for f in (S002,S005)}
    for code in sys.argv[1:] or checks:
        print(code)
        checks[code]()
