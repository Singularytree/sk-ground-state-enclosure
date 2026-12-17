"""Small analytic controls for the same evaluators as the 64-step and 360x360 runs."""
from fractions import Fraction as R
from math import comb
from pathlib import Path
from tempfile import TemporaryDirectory
import lower,upper
def require(b):
    if not b: raise ArithmeticError("end-to-end control failed")
def scaled(x,c):
    a=x*c
    require(a.denominator==1)
    return str(a.numerator)
def report(label,x,y):
    print(label,x.numerator*10**12//x.denominator,upper.up(y*10**12),'(outward x 10^12)')
def net(file,n,m):
    # X=z/m.  G=t+(3/5)t(1-t)(2/3-X), t=s/n.
    X=[R(0)]+[R(2*k-1,2*m) for k in range(1,m+1)]+[R(1)]
    rows=[X,[R(0)]*len(X)]
    for j in range(1,n+1):
        a=R(2*j-1,2*n)
        b=a-R(j*(j-1),n*n)
        rows.append([a+R(3,5)*b*(R(2,3)-x) for x in X])
    rows.append([R(1)]*len(X))
    file.write_text(''.join(' '.join(scaled(x,lower.C) for x in row)+'\n' for row in rows))
def lower_reference():
    # Normalized time moments are Catalan(k)/4^k.
    # Normalized spatial moments integrate (w/2-1/3)^(2k) against 3 sqrt(w)/2.
    s=R(0);coef=R(1)
    for j in range(25):
        if j%2==0:
            k=j//2
            t=R(comb(2*k,k),(k+1)*4**k)
            v=sum(comb(j,i)*R(1,2)**i*R(-1,3)**(j-i)*R(3,2*i+3) for i in range(j+1))
            s+=coef*R(3,5)**j*t*v
        coef*=R(1-2*j,2*(j+1))
    tail=R(1,5)**25*R(5,4)
    root=upper.sqrt_lower(R(6,5))
    return upper.piL*root*(s-tail)/12,upper.piU*(root+R(1,upper.S))*(s+tail)/12
def terminal_reference():
    c=R(4,5)
    L=c/4-upper.log_hi(1/(2*(1-upper.cdf(-c))))/c
    H=c/4+upper.log_hi(2*upper.cdf(c))/c
    require(0<H-L<R(1,10**24))
    return L,H

def nc_weights(n):
    # Integrate each Lagrange cardinal polynomial on [0,1] exactly.
    weights=[]
    for j in range(n+1):
        poly=[1];div=1
        for k in range(n+1):
            if k==j:continue
            # multiply by n*x - k
            poly=[n*a-k*b for a,b in zip([0]+poly,poly+[0])]
            div*=j-k
        weights.append(sum(R(a,i+1) for i,a in enumerate(poly))/div)
    for k in range(n+1):
        require(sum(w*R(j,n)**k for j,w in enumerate(weights))==R(1,k+1))
    return weights

def two_level_reference():
    # Use a polynomial-exact formula on each finite panel. See Section 10.
    c=R(2,5);b=2*c;r=R(49,64);t=1-r*r
    d=upper.sqrt_lower(t);dd=d+R(1,upper.S)
    M=100; N=20; step=R(10,M); scale=10**36
    weights=nc_weights(N)
    q=step   # half panel length divided by Cauchy radius 1/2
    error=20*4*(1+sum(map(abs,weights)))*q**(N+1)/(1-q)
    require(error<R(1,10**15))
    phiL=1/(upper.sqrt_lower(2*upper.piU)+R(1,upper.S))
    phiH=1/upper.sqrt_lower(2*upper.piL)
    def value(z,high):
        # A is nondecreasing on the positive axis. Bound x before evaluating A.
        x=(dd if high else d)*z
        exp=upper.exp_hi if high else upper.exp_lo
        nd=upper.cdf if high else lambda arg:1-upper.cdf(-arg)
        a=exp(b*x)*nd(b*r+x/r)+exp(-b*x)*nd(b*r-x/r)
        require(a>0)
        v=upper.sqrt_lower(a)+(R(1,upper.S) if high else 0)
        f=v*exp(-z*z/2)*(phiH if high else phiL)*scale
        return upper.up(f) if high else f.numerator//f.denominator
    lo=hi=0
    for i in range(M*N+1):
        z=step*R(i,N)
        u,v=value(z,False),value(z,True)
        require(0<u<=v)
        w=weights[i%N] if i<M*N else 0
        if i and i%N==0:w+=weights[N]
        lo+=min(w*u,w*v);hi+=max(w*u,w*v)
    expectL=2*step*lo/scale-error
    expectH=2*step*hi/scale+error+4*upper.exp_hi(c*c/2)*upper.cdf(c-10)
    require(0<expectL<expectH)
    shift=c*r*r-(c*t*t+b*(1-t*t))/4
    L=shift-upper.log_hi(1/expectL)/c
    H=shift+upper.log_hi(expectH)/c
    require(0<H-L<R(1,10**15))
    print('two-height enclosure, outward x 10^17',L*10**17//1,upper.up(H*10**17))
    return L,H

def run(full):
    if full:import audit_lower,audit_upper
    with TemporaryDirectory() as work:
        path=Path(work)/'fixture.txt'
        L,H=lower_reference()
        report('analytic lower integral',L,H)
        require(0<H-L<R(1,10**16))
        for n,m in [(16,16),(40,40),(100,100)]:
            net(path,n,m)
            print('nonzero control, lower grid',n,m)
            results=[lower.evaluate_lower(path)]
            if full:results.append(audit_lower.evaluate_lower(path))
            for val in results:
                require(H-R({16:1410,40:360,100:92}[n],10**6)<val<=L)
            if n==16:coarse=results
            else:
                require(all(x>y for x,y in zip(results,coarse)))
                coarse=results
        print('PASS lower pipelines, analytic integral and refinement')
        for change in (False,True):
            heights=[R(2 if i==0 and change else 4,5)*R((8-i)**2,64) for i in range(8)]
            path.write_text(''.join(scaled(x,10**8)+'\n' for x in heights))
            L,H=two_level_reference() if change else terminal_reference()
            report('two-height direct bound' if change else 'constant-height exact formula',L,H)
            results=[upper.evaluate_upper(path,8)]
            if full:results.append(audit_upper.evaluate_upper(path,8))
            for val in results:require(H<=val<L+R(1,10**10))
            if len(results)==2:require(abs(results[0]-results[1])<R(2,10**12))
            print('PASS eight-step control','unequal heights' if change else 'constant height')
if __name__=='__main__':run(True)
