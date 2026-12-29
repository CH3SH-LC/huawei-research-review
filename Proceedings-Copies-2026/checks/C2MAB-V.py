# Python 3 standard library. Run without -O. No network required.
from pathlib import Path
import sys,hashlib,math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run without -O')
pdf=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'C2MAB-V.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='d6d8a312b449e2f93dd1b9489b345848e72b55dabebd3ffafa94ea1030ddde5e'
print('C2MAB-V PDF verified')
# Closed-form probability bounds only. No simulated bandit rounds.
T,delta=10**8,0.001
L,K,B,pstar,fmax=2,1,1,1,1
alpha_w=alpha_c=0.01
mu1,mu2=0.75,0.5
threshold=0.1
initial=(1-mu1)*mu2
ucb1=alpha_w*math.sqrt(math.log(2*math.pi**2*K*T**3/(3*delta))/2)
assert ucb1<threshold and initial==1/8
# With an initial success, 9 further samples cannot push the average below 0.1.
assert 1/(1+9)==threshold
rate=2*(mu2-threshold)**2
failure=math.exp(-10*rate)/(1-math.exp(-rate))
prob=initial*(1-failure)
lower=(mu1-mu2)*T*prob
upper=2*B/pstar*math.sqrt(2*K*L*T*math.log(2*math.pi**2*L*T**3/(3*delta)))+fmax*(L+delta*T)
assert failure<0.14885 and lower>2659849 and upper<421864 and lower>upper
print('best arm index cap, conditional failure bound:',ucb1,failure)
print('probability lower bound, regret lower bound, Eq. 5 upper bound:',prob,lower,upper)
