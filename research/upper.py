"""One-sided fixed-point upper proof. Decimal only proposes log values."""
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
from math import isqrt
from pathlib import Path
unit=10**30
S=1<<240
M=1<<120
def check(b):
    if not b: raise ArithmeticError('upper check failed')
def up(x):return -(-x.numerator//x.denominator)
def exp_hi(x):
    check(-10000<x<10000)
    w=up(S*M/(M-x))
    for _ in range(120): w=(w*w+S-1)//S
    return F(w,S)
def exp_lo(x):
    check(-10000<x<10000)
    z=(x+M)*M
    w=z.numerator//z.denominator
    for _ in range(120): w=w*w//S
    return F(w,S)
def log_hi(x):
    with localcontext() as ctx:
        ctx.prec=52
        t=F((D(x.numerator)/D(x.denominator)).ln())+F(1,10**31)
    check(exp_lo(t)>=x)
    return t
def arct(k,n):
    return sum(F((-1)**i,(2*i+1)*k**(2*i+1)) for i in range(n))
piL=16*arct(5,36)-4*arct(239,13)
piU=16*arct(5,37)-4*arct(239,12)
def sqrt_lower(x):
    return F(isqrt((x.numerator*S*S)//x.denominator),S)
def cdf(x):
    y=abs(x); check(y<=11)
    r=y*y
    def series(high):
        t=y*S
        u=up(t) if high else t.numerator//t.denominator
        v=u
        for i in range(1,241):
            d=r.denominator*(2*i+1)
            u=(u*r.numerator+(d-1 if high else 0))//d
            v+=u
        return F(v+(u if high else 0),S)
    if x>=0:
        return F(1,2)+series(True)*exp_hi(-r/2)/sqrt_lower(2*piL)
    return F(1,2)-series(False)*exp_lo(-r/2)/(sqrt_lower(2*piU)+F(1,S))
def params(file,n=64):
    check(n in (8,64))
    v=[F(int(x),10**8) for x in file.read_text().split()]
    check(len(v)==n and min(v)>=F(1,100) and max(v)<=F(11,10))
    r=[F(k*k,n*n) for k in range(n,0,-1)]+[F(0)]
    gamma=[x/y for x,y in zip(v,r)]
    check(gamma==sorted(gamma))
    return v,r,gamma
def evaluate_upper(file,n,node=None):
    v,r,gamma=params(file,n)
    h=41
    b=v[-1]
    U=[]
    for j in range(9*h+1):
        x=F(j,h)
        z=exp_hi(b*x)*cdf(b+x)+exp_hi(-b*x)*cdf(b-x)
        U.append(F(up(unit*log_hi(z)/b),unit))
    # exp(-m / 2^42) majorants in four 14-bit chunks.
    # A shift by 42 truncates costs towards zero, thus increasing weights.
    T=1<<95; tables=[]
    for k in range(4):
        base=up(exp_hi(-F(1,1<<(42-14*k)))*S)
        tab=[];p=S
        for _ in range(16384):
            tab.append((p*T+S-1)//S)
            p=(p*base+S-1)//S
        tables.append(tab)
    w0,w1,w2,w3=tables
    for i in range(n-2,-1,-1):
        p=r[i+1]/r[i]; l=p.numerator;m=p.denominator
        d2=1-p*p
        b=v[i]; N=21*h*m//l
        V=[up(exp_hi(b*p*(U[j] if j<len(U) else F(j,h)+F(1,10**17)))*unit) for j in range(N+1)]
        V=V[:0:-1]+V
        fac=p/(h*sqrt_lower(2*piL*d2)*unit*T**4)
        Vden=2*h*h*(m*m-l*l)
        check(((N*l+9*h*m)**2<<42)//Vden<1<<56)
        U=[]
        for x in range(9*h+1 if i else 1):
            a=m*x+N*l
            val=0
            for z in V:
                y=(a*a<<42)//Vden
                val+=z*w0[y&16383]*w1[(y>>14)&16383]*w2[(y>>28)&16383]*w3[y>>42]
                a-=l
            integral=(val*fac+F(1,10**18))/(1-F(1,10**11))
            hi=log_hi(integral)/b-b*d2/2
            U.append(F(up(unit*hi),unit))
    if node is not None:
        check((U[0]*unit).denominator==1)
        node.append(int(U[0]*unit))
    result=U[0]+sum(g*(x**4-y**4) for g,x,y in zip(gamma,r,r[1:]))/4
    print('integer upper',result,'\nupper x 10^12 ceiling',up(result*10**12))
    return result

def upper(file=Path(__file__).with_name('a64.txt'),node=None):
    result=evaluate_upper(file,64,node)
    check(result<F(76316674,10**8))
    return result
if __name__=='__main__':upper()
