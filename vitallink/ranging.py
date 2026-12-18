"""Contrato de mediciones y canal TWR simulado; reemplazable por otro proveedor."""
from dataclasses import dataclass
from typing import Protocol
import numpy as np

@dataclass
class Anchor:
    id: str
    p: np.ndarray
    enabled: bool=True
@dataclass
class Range:
    anchor: str
    p: np.ndarray
    value: float
    variance: float
    latency: float
    # Indicador para evaluación de simulación, no usado por EKF.
    nlos: bool
class RangingProvider(Protocol):
    def measure(self,p,anchors)->list[Range]: ...

class TWR:
    def __init__(self,terrain,cfg,rng): self.terrain=terrain; self.cfg=cfg; self.rng=rng; self.attempts=0; self.received=0
    def measure(self,p,anchors):
        out=[]
        for a in anchors:
            if not a.enabled: continue
            self.attempts+=1
            horizontal=float(np.linalg.norm(p-a.p)); dz=float(self.terrain.elevation(*p)+1.6-self.terrain.elevation(*a.p)-5.)
            d=float(np.hypot(horizontal,dz)); obstruction=self.terrain.obstruction(p,a.p); nlos=obstruction>2
            # Modelo probabilístico de pérdidas, no simulación de PHY LoRa.
            prob=(.97 if not nlos else .68*np.exp(-obstruction/55))*np.exp(-.15*(d/self.cfg.range_limit)**2)
            if d>self.cfg.range_limit or self.rng.random()>prob: continue
            sigma=(self.cfg.nlos_sigma if nlos else self.cfg.range_sigma)*(1+.3*d/self.cfg.range_limit)
            bias=self.rng.exponential(self.cfg.nlos_bias) if nlos else 0.
            value=max(.1,d+bias+self.rng.normal(0,sigma)); self.received+=1
            # El EKF convencional desconoce NLOS y usa R nominal constante.
            out.append(Range(a.id,a.p.copy(),float(value),self.cfg.range_sigma**2,float(self.rng.uniform(.08,.45)),bool(nlos)))
        return out
