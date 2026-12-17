"""Independent controls and malformed certificate tests, including a weak feasible net."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import lower as l, upper as u
from run import verdict
full='--full' in sys.argv
if full:
    import audit_lower as al, audit_upper as au, flint
    print('python-flint',flint.__version__)
def check(b):
    if not b: raise RuntimeError('control failed')
def rejects(name,fn,*args):
    try:fn(*args)
    except (ValueError,ArithmeticError) as err:
        print('REJECT',name,fn.__module__,type(err).__name__)
        return
    raise RuntimeError('unexpected acceptance '+name)
base=Path(__file__).parent
C=l.C
print('REPLICA SYMMETRIC control')
check(F('0.79788456080286535587')**2* u.piU < 2 < F('0.79788456080286535589')**2*u.piL)
print('0.79788456080286535587 < sqrt(2/pi) < 0.79788456080286535589')
a=F(4,5)
# Independent lower for log(2 Phi(a)) using the complementary upper CDF.
z=a/4+u.log_hi(2*u.cdf(a))/a
check(z < F('0.76884185'))
check(u.exp_hi((F('0.76884184')-a/4)*a)<2*(1-u.cdf(-a)))
print('0.76884184 < constant-height value at 4/5 < 0.76884185')
for x in [F(-11),F(-1),F(0),F(1,10**18),F(11)]:
    check(1<=u.cdf(x)+u.cdf(-x)<1+F(1,10**28))
    check(u.exp_lo(x)<=u.exp_hi(x) and u.exp_lo(x)*u.exp_lo(-x)<=1<=u.exp_hi(x)*u.exp_hi(-x))
    if full:
        au.ctx.prec=200
        w=au.ball(x)
        check(au.ball(u.cdf(x))>=(-w/au.A(2).sqrt()).erfc()/2 or x==0)
print('PASS CDF, exponential and sign controls')
for k in [0,1,7,10**30+15]:
    Z=[[k*k*comb(4,i)*comb(6,j) for j in range(7)] for i in range(5)]
    check(l.bound(Z)==k)
    if full:check(al.integrate(al.M(5,7,[k*k]+[0]*34))==k)
print('PASS constant radicands including zero')
# Test nonconstant polynomial squares with a known integral.
import random
rng=random.Random(8261)
for _ in range(128):
    p=[rng.randrange(1,10**13) for _ in range(4)]
    # sqrt polynomial in power coordinates, 1, t, z, t*z
    a,b,c,d=p
    coeff=[[comb(2,i)*comb(3,j)*(6*a+3*b*i+2*c*j+d*i*j) for j in range(4)] for i in range(3)]
    known=6*F(4*a+2*b+2*c+d,4)
    check(l.bound(l.square(coeff))==int(known))
    if full:
        v=al.Poly([6*a,6*c]+[0]*5+[6*b,6*d])**2
        check(al.integrate(al.M(5,7,v.coeffs()+[0]*(35-len(v))))==int(known))
print('PASS 128 nonconstant exact-square integrals')
with TemporaryDirectory() as t:
    temp=Path(t)/'trial'
    x,g=l.read(base/'net.txt')
    for problem in ['repeated coordinate','outside range','wrong start','decrease in time','malformed']:
        xx=x.copy();gg=[row.copy() for row in g]
        if problem=='repeated coordinate':xx[1]=0
        elif problem=='outside range':gg[10][50]=2*C
        elif problem=='wrong start':gg[0][0]=1
        elif problem=='decrease in time':gg[150]=gg[10][:]
        else:gg[-3].pop()
        temp.write_text(''.join(' '.join(map(str,row))+'\n' for row in [xx]+gg))
        rejects(problem,l.read,temp)
        if full:rejects(problem,al.lower,temp)
    temp.write_text(f'0 {C//2} {C}\n0 0 0\n{C//2} {C//2} {C//2}\n{C} {C} {C}\n')
    rejects('feasible atoms-only net, inadequate integral',l.lower,temp)
    if full:rejects('feasible atoms-only net, inadequate integral',al.lower,temp)
    for problem in ['negative','decreasing gamma','oversized','truncated']:
        v=list(map(int,(base/'a64.txt').read_text().split()))
        if problem=='truncated':v.pop()
        else:v[12]={'negative':-7,'decreasing gamma':10**6,'oversized':2*10**8}[problem]
        temp.write_text(' '.join(map(str,v)))
        rejects(problem,u.params,temp)
        if full:rejects(problem,au.read,temp)
rejects('wrong upper bound',verdict,F('0.7631666'),F('0.764'))
rejects('reversed interval',verdict,F('0.7631667'),F('0.7631666'))
import controls
controls.run(full)
print('PASS all controls')
