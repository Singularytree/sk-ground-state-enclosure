"""Directed balls for elementary functions, integer ceiling for every Gaussian term."""
from math import isqrt
from fractions import Fraction as R
from flint import arb as A,ctx
import pathlib
root=pathlib.Path(__file__).resolve().parent
def check(ok):
    if not ok: raise ValueError('invalid upper certificate or bound')
def read(path,n=64):
    check(n in (8,64))
    v=[R(int(x),10**8) for x in path.read_text().split()]
    check(len(v)==n and all(R(1,100)<=x<=R(11,10) for x in v))
    r=[R(i*i,n*n) for i in range(n,-1,-1)]
    check(all(v[i]*r[i+1]<=v[i+1]*r[i] for i in range(n-1)))
    return v,r
def ball(x):return A(x.numerator)/x.denominator
def evaluate_upper(path,n,h=40):
    ctx.prec=160
    a,r=read(path,n)
    check(h>=40)
    def cv(z):return int(z.upper().ceil().unique_fmpz())
    S=10**36
    B=10**28
    def top(z):return cv(z*B)
    def nd(x):return (-x/A(2).sqrt()).erfc()/2
    b=ball(a[-1]); U=[]
    for j in range(9*h+1):
        x=A(j)/h
        U.append(top(((b*x).exp()*nd(b+x)+(-b*x).exp()*nd(b-x)).log()/b))
    for i in range(n-2,-1,-1):
        b=ball(a[i]); k=n-i
        l=(k-1)**2; m=k*k
        p=A(l)/m
        # 2 h^2 (m^2-l^2) is the common denominator of all exponents
        den=2*h*h*(m*m-l*l)
        J=21*h*m//l
        V=[top((b*p*(A(t)/B)).exp()) for t in U]
        V.extend(top((b*p*(A(j)/h+A('1e-17'))).exp()) for j in range(len(V),J+1))
        V=V[:0:-1]+V
        dec=cv((-A(2*l*l)/den).exp()*S)
        fac=p/(h*(A.pi()*2*(1-p*p)).sqrt())
        def ray(c,j,step):
            # c>=0 is the distance numerator at this first point
            W=cv((-A(c*c)/den).exp()*S)
            D=cv((-A(2*c*l+l*l)/den).exp()*S)
            s=0
            end=len(V) if step==1 else -1
            for y in range(j,end,step):
                s+=W*V[y]
                W=(W*D+S-1)//S
                D=(D*dec+S-1)//S
            return s
        U=[]
        for j in range(9*h+1 if i else 1):
            t,c=divmod(m*j,l)
            Z=ray(c,J+t,-1)+ray(l-c,J+t+1,1)
            I=(A(Z)/(S*B)*fac+A('1e-18'))/(1-A('1e-11'))
            U.append(top(I.log()/b-b*(1-p*p)/2))
    ans=R(U[0],B)+sum(v*(x**4-y**4)/(4*x) for v,x,y in zip(a,r,r[1:]))
    print('upper exact',ans,'\nupper ball',ball(ans))
    return ans

def upper(path=root/'a64.txt',h=40):
    ans=evaluate_upper(path,64,h)
    check(ans<R(76316674,10**8))
    return ans
if __name__=='__main__':upper()
