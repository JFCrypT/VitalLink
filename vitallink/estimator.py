"""EKF convencional 2D. x = [este,norte,ve,vn]. No recibe posición verdadera."""
from typing import Protocol
import numpy as np
from scipy.optimize import least_squares

class Estimator(Protocol):
    def predict(self,dt): ...
    def correct(self,measurements): ...

class EKF:
    def __init__(self,terrain,cfg): self.terrain=terrain; self.cfg=cfg; self.x=None; self.P=None; self.last_nis=None
    def observation(self,p,a):
        delta=p-a; dz=float(self.terrain.elevation(*p)+1.6-self.terrain.elevation(*a)-5.)
        d=max(float(np.hypot(np.linalg.norm(delta),dz)),1e-8)
        return d,(delta+dz*self.terrain.grad(p))/d
    def initialize(self,ms):
        if len(ms)<3: return False
        a=np.array([m.p for m in ms]); guess=a.mean(axis=0)
        if np.linalg.matrix_rank(a-a.mean(axis=0))<2: return False
        def residual(p): return np.array([(self.observation(p,m.p)[0]-m.value)/np.sqrt(m.variance) for m in ms])
        fit=least_squares(residual,guess,bounds=([-3000,-3000],[3000,3000]))
        if not fit.success or np.linalg.matrix_rank(fit.jac)<2: return False
        cov=np.linalg.pinv(fit.jac.T@fit.jac)+np.eye(2)*100
        self.x=np.r_[fit.x,[0.,0.]]; self.P=np.zeros((4,4)); self.P[:2,:2]=cov; self.P[2:,2:]=np.eye(2)*2.25
        return True
    def predict(self,dt):
        if self.x is None: return
        F=np.eye(4); F[:2,2:]=np.eye(2)*dt
        G=np.vstack([np.eye(2)*dt**2/2,np.eye(2)*dt]); Q=self.cfg.accel_sigma**2*(G@G.T)
        self.x=F@self.x; self.P=F@self.P@F.T+Q; self.last_nis=None
    def correct(self,ms):
        if self.x is None: return self.initialize(ms)
        if not ms: return False
        obs=[self.observation(self.x[:2],m.p) for m in ms]; h=np.array([o[0] for o in obs]); H=np.zeros((len(ms),4)); H[:,:2]=np.array([o[1] for o in obs]); R=np.diag([m.variance for m in ms]); innovation=np.array([m.value for m in ms])-h
        S=H@self.P@H.T+R; K=np.linalg.solve(S,H@self.P).T; self.last_nis=float(innovation@np.linalg.solve(S,innovation)); self.x=self.x+K@innovation
        A=np.eye(4)-K@H; self.P=A@self.P@A.T+K@R@K.T; self.P=(self.P+self.P.T)/2
        return True
    def ellipse(self):
        if self.P is None:return None
        return (self.P[:2,:2]*5.991).tolist() # matriz de forma de elipse nominal 95%
