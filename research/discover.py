"""Heuristic proposal stage only. No output is trusted by the checkers."""
import numpy as np
from scipy.special import ndtr
from scipy.optimize import minimize
from scipy.interpolate import CubicSpline, PchipInterpolator
import sys
def optimize(n):
 r=(1-np.arange(n+1)/n)**2
 w=np.linspace(0,8,161)
 E=[]; v=[]
 for i in range(n-1):
    p=r[i+1]/r[i]; d=np.sqrt(1-p*p)
    x=w[:,None]
    y=np.arange(-int(np.ceil((10/p)*20)),len(w))*.05*p
    k=np.exp(-.5*((x-y)/d)**2)*(.05*p/d/np.sqrt(2*np.pi))
    E.append((p,d,y,k))
 def obj(a):
    s=a[-1]
    u=np.log(np.exp(s*w)*ndtr(w+s)+np.exp(-s*w)*ndtr(-w+s))/s
    def last(s):return np.log(np.exp(s*w)*ndtr(w+s)+np.exp(-s*w)*ndtr(-w+s))/s
    der=[(last(s+1e-5)-last(s-1e-5))/2e-5]; mats=[]
    for i in reversed(range(n-1)):
        p,d,y,k=E[i]; b=a[i]
        U=np.abs(y); U[-321:]=np.r_[u[:0:-1],u]*p
        A=np.exp(b*U)
        B=np.exp(b*y)
        H=k@(A-B)+np.exp(b*w+.5*(b*d)**2)
        Hp=k@(A*U-B*y)+np.exp(b*w+.5*(b*d)**2)*(w+b*d*d)
        u=np.log(H)/b-.5*b*d*d
        der.append((Hp/H-u)/b-d*d)
        J=k[:,-321:]*A[-321:]
        J=J[:,160:]+np.c_[np.zeros(len(w)),J[:,159::-1]]
        mats.append(p*J/H[:,None])
    v=np.eye(1,len(w))[0]; g=[]
    for D,J in zip(der[::-1],mats[::-1]+[None]):
        g.append(v@D)
        if J is not None:v=v@J
    cost=(r[:-1]**4-r[1:]**4)/(4*r[:-1])
    return u[0]+cost@a,np.array(g)+cost
 # Rescale variables to help the optimizer
 scale=np.minimum(50,r[:-1]**(-1.25)); a0=(.41+.6*r[:-1]**3)*(1+1/np.arange(n,0,-1))
 out=minimize(lambda x:(lambda val,g:(val,g*scale))(*obj(x*scale)),a0/scale,jac=True,method='L-BFGS-B',bounds=[(.01/z,1.8/z) for z in scale],options={'ftol':1.e-15,'gtol':1.e-10,'maxiter':600,'maxcor':30})
 a=out.x*scale
 print(n,out.message,out.fun,out.nit, np.max(abs(out.jac)),flush=True)
 print(np.c_[r[:-1],a,a/r[:-1]])
 np.savetxt('a'+str(n)+'.txt',np.round(a*10**8).astype(int),fmt='%d')
if __name__=='__main__': optimize(int(sys.argv[1]))
