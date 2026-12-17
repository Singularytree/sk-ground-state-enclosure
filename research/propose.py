"""Generate integer control net. Discovery only."""
import numpy as np
from scipy.special import ndtr
from scipy.interpolate import CubicSpline, PchipInterpolator
import sys
def smooth(t):return t**3*(10+t*(-15+6*t))
def gen(nt,nm):
 s=(np.arange(nt)+.5)/nt
 t=smooth(s**1.5)
 z=(np.arange(nm)+.5)/nm
 grid=smooth(z)**1.35
 a=np.loadtxt('a64.txt')/10**8
 r=(1-np.arange(65)/64)**2
 mid=np.sqrt((r[:-1]**2+r[1:]**2)/2)
 fun=CubicSpline(np.r_[0,.004,mid[::-1][5:],1],np.r_[.652,.652,(a/r[:-1]*mid)[::-1][5:],0])
 k=np.searchsorted(t,.025)
 T=np.r_[0,t[k:],1.]
 R=np.sqrt(1-T); rho=R[1:]/R[:-1]
 D=np.sqrt(1-rho*rho)
 A=fun(np.sqrt((1+rho**2)/2)*R[:-1])/np.sqrt((1+rho**2)/2)
 A[0]=.035
 h=min(.014,D.min()/6)
 w=np.linspace(0,8,int(np.ceil(8/h))+1);h=w[1]
 print('step',h,'knots',nt,nm,flush=True)
 def kern(p,d,x,y):
    K=np.exp(-.5*((x[:,None]-y[None,:])/d)**2)/(np.sqrt(2*np.pi)*d)
    return K
 def W(a,p,d,x,u,m):
    y=p*w
    K=kern(p,d,x,y)*p*h; K[:,0]*=.5
    L=kern(p,d,x,-y)*p*h; L[:,0]*=.5
    A=np.exp(a*p*u)
    em=np.exp(-a*y)
    # Extend the negative tail with the |w| asymptote
    base=np.exp(a*x+.5*(a*d)**2)
    corr=np.exp(-a*x+.5*(a*d)**2)*ndtr((-8*p-x)/d+a*d)-base*ndtr((-8*p-x)/d-a*d)
    b=base+K@(A-1/em)+L@(A-em)+corr
    c=base+K@(A*m-1/em)-L@(A*m+em)-corr-2*base*ndtr((-8*p-x)/d-a*d)
    return (np.log(b)/a-a*d*d/2,c/b)
 a=A[-1]
 B=np.exp(a*w)*ndtr(w+a); C=np.exp(-a*w)*ndtr(-w+a)
 U=[np.log(B+C)/a]; M=[(B-C)/(B+C)]
 for i in reversed(range(len(A)-1)):
    u,m=W(A[i],rho[i],D[i],w,U[-1],M[-1])
    U.append(u);M.append(m)
 U=U[::-1];M=M[::-1]
 print('trial',U[0][0]+np.dot(A/R[:-1],R[:-1]**4-R[1:]**4)/4,flush=True)
 def get(x,m,d):
    m=m.copy();m[0]=0
    j=np.searchsorted(m,grid[-1])+2
    tail=1-CubicSpline(x,d).antiderivative()(x)
    j=min(j,np.searchsorted(m,1-2e-14))
    return CubicSpline(m[:j],tail[:j])(grid.clip(max=m[j-1]))
 G=[]
 # At very early times use the first, constant-height segment.
 for time in t[:k]:
    a=A[0]; r0=np.sqrt(1-time)
    x=np.arange(0,8,.006)*np.sqrt(time)
    if time<.0125:
        u,m=W(a*r0,R[1]/r0,np.sqrt(T[1]-time)/r0,x/r0,U[1],M[1]);u*=r0
    else:
        u=CubicSpline(w,U[1])(x/r0)*r0
        m=CubicSpline(w,M[1])(x/r0)
    d=np.sqrt(2/np.pi/time)*np.exp(-.5*x*x/time+a*(u-U[0][0])-.5*a*a*time)
    G.append(get(x,m,d))
 # Replace the near-knot samples using a fine local convolution
 # by integrating directly on a Gaussian grid.
 for i in range(k):
    time=t[i]
    if time<.0125:continue
    a=A[0];x=np.arange(0,8,.009)*np.sqrt(time)
    Z=np.arange(-9,9.001,.12)
    y=np.abs(x[:,None]+np.sqrt(T[1]-time)*Z)
    K=np.exp(a*R[1]*CubicSpline(w,U[1])(y/R[1])-.5*Z**2)*.12/np.sqrt(2*np.pi)
    b=K.sum(1)
    m=(K*Z).sum(1)/b/(a*np.sqrt(T[1]-time))
    u=np.log(b)/a-.5*a*(T[1]-time)
    d=np.sqrt(2/np.pi/time)*np.exp(-.5*x*x/time+a*(u-U[0][0])-.5*a*a*time)
    G[i]=get(x,m,d)
 for i in range(1,len(A)):
    a=A[i-1];p=rho[i-1];sd=D[i-1]
    if i==1:
        d=2*p*kern(p,sd,np.array([0]),p*w)[0]*np.exp(a*(p*U[i]-U[0][0])-.5*(a*sd)**2)
    else:
        KK=kern(p,sd,w,p*w)+kern(p,sd,w,-p*w)
        v=d*np.exp(-a*U[i-1]);v[0]*=.5
        d=(v@KK)*h*p*np.exp(a*p*U[i]-.5*(a*sd)**2)
    G.append(get(w,M[i],d))
 G=np.minimum.accumulate(np.maximum.accumulate(np.clip(G,0,1),axis=0),axis=1)
 return np.vstack([np.r_[0,grid,1],np.zeros(nm+2),np.c_[np.ones(nt),G,np.zeros(nt)],np.ones(nm+2)])
if __name__=='__main__':
 g=gen(int(sys.argv[1]),int(sys.argv[2]))
 np.savetxt('net.txt',np.round(g*10**13).astype(np.int64),fmt='%d')
