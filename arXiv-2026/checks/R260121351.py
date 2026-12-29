# Python 3, standard library. Run without -O. No network or training.
from pathlib import Path
import hashlib, sys, math
from fractions import Fraction as F
if not __debug__: raise SystemExit('Run with Python assertions enabled.')
pdf = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'papers'/'R260121351.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'a8a974a95a7a519a346086ab9702afcabc55b84ce59c0c44dd8ef0292d17defc', 'PDF version mismatch'
print('R260121351', 'PDF SHA-256 OK')
# Figure 3, p. 9. Transcribed positions in PDF points, upper-left origin.
# Left x grid at 0 and 25. Horizontal lines 0.30 and 0.70.
def abscissa(x):
    return 25*(x-127.6012)/(236.8055-127.6012)
def ordinate(y):
    return .30+.40*(171.5220-y)/(171.5220-98.7246)
xs = [131.9694,136.3376,145.0739,162.5466,171.2829,197.4920,232.4373]
ys = [152.1600,125.3665,106.3489,95.8152,109.7570,143.2794,168.2920]
yt = [147.8490,124.3038,106.3489,95.2276,99.2271,133.6869,158.6170]
plotted = [round(abscissa(x)) for x in xs]
assert plotted == [1,2,4,8,10,16,24]
assert abs(abscissa(168.2284)-9.3) < .002
for s in (ys,yt):
    print('Fig. 3 left, graph readings', [(r,round(ordinate(y),3)) for r,y in zip(plotted,s)])
    assert plotted[s.index(min(s))] == 8
target = 8
print('r=24, plotted separation / blue',ordinate(yt[-1])/ordinate(ys[-1])-1)
print('r=24, plotted separation / orange',1-ordinate(ys[-1])/ordinate(yt[-1]))
# Eqs. (4), (8), (10), Cor. 4.5, Sec. 5.2.
B = 256
aA,bA,aF,bF,aC,bC = .00165,50,.083,100,.022,20
def G(r):
    return max(aC*r*B+bC,aF*r*B+bF)
def avg(t):
    return aA*B*t+bA
def mf(t,r):
    return r*B/((r+1)*max(avg(t),G(r)))
def optimum(t):
    candidates = [min((avg(t)-bC)/(aC*B),(avg(t)-bF)/(aF*B)),
                  math.sqrt(bC/(aC*B)), math.sqrt(bF/(aF*B)),
                  (bC-bF)/(B*(aF-aC))]
    return max((r for r in candidates if r>0),key=lambda r:mf(t,r))
sweep = [1,2,4,8,16,24,32]
for t in (100+499,100+499/2+294500/1000,150074/B):
    r = optimum(t)
    print('theta, continuous optimum, rounded, integer optimum, sweep optimum, plotted-set optimum, MF loss at 8',
          t,r,round(r),*(max(grid,key=lambda j:mf(t,j)) for grid in (range(1,33),sweep,plotted)),1-mf(t,8)/mf(t,r))
    assert max(sweep,key=lambda j:mf(t,j)) == 8
assert round(optimum(150074/B),2) == 9.30
assert round(optimum(599),2) == 9.55
assert round(optimum(644),2) == 10.45
for r in (9.3,9,10):
    print('ratio, error relative to 8, relative to prediction',r,(r-target)/target,(r-target)/r)
    assert (r-target)/r > .1
# Nonnegative tail integrand for E[max] on [0,10], from Eq. (5).
# The neglected tail is <= r * phi(10). Compare two step sizes.
phi = lambda x: math.exp(-x*x/2)/math.sqrt(2*math.pi)
def kappa(r,n):
    def q(x):
        p = math.erfc(x/math.sqrt(2))/2
        return -math.expm1(r*math.log1p(-p))-p**r
    h = 10/n
    return h*(q(0)+q(10)+sum((4 if j%2 else 2)*q(j*h) for j in range(1,n)))/3
for r,mc,tab in [(2,2.98,3.00),(4,5.52,5.47),(8,7.74,7.57),(12,8.88,8.66),(16,9.66,9.39),(24,11.37,11.01)]:
    k = kappa(r,2048)
    assert abs(k-kappa(r,1024)) < 1e-8
    print('r, kappa, MC, CLT in table',r,k,mc,tab)
    for out in (499,500): # Section 4.2 / A.3
        prediction = 100*math.sqrt(9900+out*(out+1))*k/((100+out)*math.sqrt(B))
        print('out, CLT (%), abs. MC gap (pp)',out,prediction,abs(prediction-mc))
        if r == 24:
            assert abs(prediction-mc) > 1
            assert abs(prediction-tab) > .65
        else:
            assert abs(prediction-tab) < .01
# Eqs. (8)-(9): (max_i Z_i - z)_+ <= sum_i (Z_i-z)_+.
# For z>0, E[(Z-z)_+] <= integral_z^infty t*phi(t)dt = phi(z).
for mu,sigma in [(avg(599),aA*16*math.sqrt(259400)),
                 (avg(600),aA*16*math.sqrt(260400)),
                 (aA*150074+bA,aA*7992)]:
    z = (G(24)-mu)/sigma
    bound = sigma*24*phi(z)
    print('G,mu,sigma,z,cycle-time correction upper bound',G(24),mu,sigma,z,bound)
    assert z > 22 and bound < 1e-103
# Equations (27), (29), (31). Multipliers of 3H B_e / beta_net
experts_per_card = 2  # illustrative only
assert experts_per_card != 1
print('Eq. (29) left/right variable-term multipliers for illustrative case:',experts_per_card,1)
