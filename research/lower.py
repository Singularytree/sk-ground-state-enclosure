"""Exact lower certificate. Only Python integers and Fractions."""
from math import comb,isqrt
from fractions import Fraction as R
from pathlib import Path
C=10**13
BASE=17280*C**7
DEN=isqrt(BASE)+1
root=Path(__file__).resolve().parent
def check(ok):
    if not ok: raise ValueError('invalid lower certificate or bound')
def read(path):
    data=[list(map(int,row.split())) for row in path.read_text().splitlines()]
    x,*g=data
    check(len(x)>=3 and len(g)>=3 and all(len(row)==len(x) for row in g))
    check(x[0]==0 and x[-1]==C and all(a<b for a,b in zip(x,x[1:])))
    check(g[0]==[0]*len(x) and g[-1]==[C]*len(x))
    check(all(a>=b for row in g for a,b in zip(row,row[1:])))
    check(all(a<=b for u,v in zip(g,g[1:]) for a,b in zip(u,v)))
    return x,g
def bez(x):
    v=[x[0]*2]+[a+b for a,b in zip(x[1:-1],x[2:-1])]+[x[-1]*2]
    return list(zip(v,[2*z for z in x[1:-1]],v[1:]))
def cells(x,g):
    d=[(b-a,c-b) for a,b,c in bez(x)]
    rows=[bez(row) for row in g]
    n=len(rows)-2
    for s in range(1,n+1):
        q=[0,0]; tail=[0,0]; buf=[]
        for j in reversed(range(len(d))):
            a,b=d[j]
            y=rows[s][j]
            l=rows[s-1][j];r=rows[s+1][j]
            low=[2*u if s==1 else u+v for u,v in zip(l,y)]
            high=[2*u if s==n else u+v for u,v in zip(r,y)]
            mid=[2*u for u in y]
            flux=[]
            for e,(L,H) in enumerate(((low,mid),(mid,high))):
                u,v,w=[i-jj for i,jj in zip(H,L)]
                h=tail[e]; k=h+3*b*w; t=k+2*b*v+a*w; m=t+b*u+2*a*v
                tail[e]=m+3*a*u
                f=[tail[e],m,t,k,h]
                q[e]+=sum(f[i]*comb(4,i)*(a*(10//comb(5,i))+b*(10//comb(5,i+1))) for i in range(5))
                flux.append(f)
            p=[(u-v,v-w) for u,v,w in (low,mid,high)]
            buf.append((d[j],p,flux))
        check(min(q)>0)
        yield q,buf
# Coefficients multiplied by binomial weights. Ordinary convolution multiplies them.
def rad(q,d,p,f):
    a,b=d
    H=[]
    for row in f:
        u,v,w,x,y=row
        H.append([a*u,b*u+4*a*v,4*b*v+6*a*w,6*b*w+4*a*x,4*b*x+a*y,b*y])
    L,R=H
    h=[ [q[0]*a0 for a0 in L], [q[0]*b0+q[1]*a0 for a0,b0 in zip(L,R)], [q[1]*b0 for b0 in R] ]
    z=[[0]*7 for _ in range(5)]
    for i,(l,r) in enumerate(p):
        if i==1:l*=2;r*=2
        for j,row in enumerate(h):
            y=z[i+j]
            for k,x in enumerate(row):
                y[k]+=l*x;y[k+1]+=r*x
    return z
# 6*20=120, 4*15=60, lcm is 720.
W=720
weights=[W//(comb(4,i)*comb(6,j)) for i in range(5) for j in range(7)]
check(all(w*comb(4,i//7)*comb(6,i%7)==W for i,w in enumerate(weights)))
def cubic(r):
    a,b,c,d,e,f,g=r
    u=isqrt(729*a)
    v=isqrt(64*a+32*b+16*c+8*d+4*e+2*f+g)
    w=isqrt(a+2*b+4*c+8*d+16*e+32*f+64*g)
    x=isqrt(729*g)
    return [2*u,18*v-9*w-5*u+2*x,18*w-9*v-5*x+2*u,2*x]
def square(a):
    t=[[0]*7 for _ in range(5)]
    for i,s in enumerate(a):
        for j,r in enumerate(a):
            k=t[i+j]
            for u,x in enumerate(s):
                for v,y in enumerate(r):k[u+v]+=x*y
    return t
def bound(z):
    if not any(map(any,z)):return 0
    l=cubic([16*x for x in z[0]]);r=cubic([16*x for x in z[4]])
    m=cubic([sum(row) for row in zip(*z)])
    a=[l,[4*y-x-t for x,y,t in zip(l,m,r)],r]
    # coefficients of the polynomial A in ordinary Bernstein form, scaled by 6
    v=[x*(6//(comb(2,i)*comb(3,j))) for i,row in enumerate(a) for j,x in enumerate(row)]
    raw=[x*w for x,w in zip(sum(z,[]),weights)]
    if min(v)<=0 or min(raw)<=0:
        return sum(isqrt(x//W) for x in raw)//35
    err=[216**2*x-w*y for x,w,y in zip(raw,weights,sum(square(a),[]))]
    mn=isqrt(216**2*min(raw)//W)+min(v)//6
    mx=isqrt(216**2*max(raw)//W)+1+(max(v)+5)//6
    neg=sum(x for x in err if x<0)
    pos=sum(err)-neg
    return max(0,(sum(v)*350+pos//mx+neg//mn)//(W*35*216))
def evaluate_lower(path=root/'net.txt',verbose=True,rows=None):
    x,g=read(path)
    S=0;Q=0
    for i,(q,buf) in enumerate(cells(x,g)):
        before=S
        Q+=sum(q)
        for d,p,f in buf:S+=bound(rad(q,d,p,f))
        if rows is not None:rows.append(S-before)
        if verbose and i%60==59:print('row',i+1,'running lower x 10^12',10**12*S//DEN,flush=True)
    check(Q==1440*C**3)
    print('lower exact',R(S,DEN),'\nlower x 10^12 floored',10**12*S//DEN,flush=True)
    return R(S,DEN)

def lower(path=root/'net.txt',verbose=True,rows=None):
    result=evaluate_lower(path,verbose,rows)
    check(result>R(76316659,10**8))
    return result
if __name__=='__main__':lower()
