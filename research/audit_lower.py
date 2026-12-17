"""Separate proof by integration in power coordinates and quartic/sextic interpolation."""
from pathlib import Path
from math import comb,isqrt,lcm
from fractions import Fraction
from flint import fmpz_mat as M,fmpz_poly as Poly
unit=10**13
den=isqrt(4*2*48*5760*unit**7)+1
def require(b):
    if not b: raise ArithmeticError('audit failed')
def transform(n):
    return M([[comb(n-i,j-i) if i<=j else 0 for i in range(n+1)] for j in range(n+1)])
def sampling(n):
    return M([[i**k*(n-i)**(n-k) for k in range(n+1)] for i in range(n+1)])
def flatten(v):
    return Poly([x for row in v.tolist() for x in (row+[0]*6)])
def weights(n,m):
    v=[comb(n,i)*comb(m,j) for i in range(n+1) for j in range(m+1)]
    f=lcm(*v)
    return [f//x for x in v],f
wa,sa=weights(4,6);wb,sb=weights(8,12)
L=transform(4);R=transform(6).transpose()
U=sampling(4);V=sampling(6).transpose()
J,dj=U.inv().numer_denom(); K,dk=V.inv().numer_denom()
scale=int(dj*dk)//(4**2*6**3)
require(scale*3456==dj*dk)
elevate=flatten(M([[comb(4,i)*comb(6,j) for j in range(7)] for i in range(5)]))
def integrate(Z):
    # Z in the ordinary power basis, degree (4,6).
    B=L*Z*R
    samples=U*B*V
    A=J*M(5,7,[isqrt(x) for x in samples.entries()])*K
    f=[int(t)*w for t,w in zip(A.entries(),wa)]
    lo=min(f)
    if lo<=0:
        return sum(isqrt(int(v)*w//sa) for v,w in zip(B.entries(),wa))//35
    err=flatten(A)**2-flatten(B)*elevate*(scale**2)
    excess=sum(max(0,int(v))*w for v,w in zip(err.coeffs(),wb))
    # mean(A) - integrated positive residual / min(A)
    return max(0,(sum(f)*117*sb*lo-excess*sa**2*35)//(scale*35*sa*117*sb*lo))
def patch(l,v,r,i,n):
    b=2*l if i==1 else l+v
    c=2*r if i==n else r+v
    return (b,4*v-2*b,b-4*v+c)
def evaluate_lower(path=Path(__file__).with_name('net.txt')):
    X,*G=[list(map(int,l.split())) for l in path.read_text().splitlines()]
    N,MZ=len(G)-2,len(X)-2
    require(N>0 and MZ>0 and all(len(r)==len(X) for r in G))
    require(X[0]==0 and X[-1]==unit and all(t>s for t,s in zip(X[1:],X)))
    require(set(G[0])=={0} and set(G[-1])=={unit})
    require(all(sorted(r,reverse=True)==r for r in G) and all(list(c)==sorted(c) for c in zip(*G)))
    total=0;clock=0
    for i in range(1,N+1):
        col=[patch(l,v,r,i,N) for l,v,r in zip(*G[i-1:i+2])]
        rest=[0,0];q=[0,0];batch=[]
        for j in range(MZ,0,-1):
            _,a,b=patch(*X[j-1:j+2],j,MZ)
            D=Poly([a,2*b])
            g=[patch(*u,j,MZ) for u in zip(*col[j-1:j+2])]
            p=[-Poly([y,2*z]) for x,y,z in g]
            f=[]
            for h in range(2):
                v=D*Poly(list(g[h+1]))*(h+1)
                coeff=[-int(v[w])*(12//(w+1)) for w in range(4)]
                rest[h]-=sum(coeff)
                flux=Poly([rest[h]]+coeff)
                f.append(flux)
                q[h]+=sum(int(c)*(60//(w+1)) for w,c in enumerate((flux*D).coeffs()))
            batch.append((p,D,f))
        require(q[0]>0 and q[0]+q[1]>0)
        clock+=2*q[0]+q[1]
        for p,D,(f0,f1) in batch:
            if all(not pp for pp in p) or (not f0 and not f1):continue
            u,v,w=f0*D*q[0],D*(f0*q[1]+f1*q[0]),f1*D*q[1]
            a,b,c=p
            Z=[a*u,b*u+a*v,c*u+b*v+a*w,c*v+b*w,c*w]
            total+=integrate(M([r.coeffs()+[0]*(7-len(r)) for r in Z]))
        if i%60==0:print('audit row',i,'running x 10^12',total*10**12//den,flush=True)
    require(clock==2*5760*unit**3)
    print('audit lower',Fraction(total,den))
    return Fraction(total,den)

def lower(path=Path(__file__).with_name('net.txt')):
    result=evaluate_lower(path)
    require(result>Fraction(76316659,10**8))
    return result
if __name__=='__main__':lower()
