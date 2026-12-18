"""Movimiento peatonal sintético con pendientes, pausas, vueltas y fatiga."""
from dataclasses import dataclass
import numpy as np

# Caminos hipotéticos; no representan senderos oficiales.
ROUTES=[ [(-580,-420),(-420,-300),(-310,-70),(-480,120),(-320,350),(-70,490),(160,440),(230,180),(60,-50),(-150,-230)],
         [(450,-500),(610,-360),(540,-110),(350,80),(510,320),(330,550),(100,630),(-90,480),(110,180),(280,-150)],
         [(-720,220),(-540,440),(-370,510),(-90,300),(140,260),(360,100),(440,-180),(190,-380),(-70,-460),(-350,-280),(-550,-40)] ]

@dataclass
class Patrol:
    id: str
    route: np.ndarray
    rng: np.random.Generator
    index: int=0
    distance: float=0.
    moving_time: float=0.
    pause: float=0.
    until_rest: float=0.
    battery: float=100.
    sos: bool=False
    def __post_init__(self):
        self.p=self.route[0].astype(float).copy(); self.v=np.zeros(2); self.until_rest=float(self.rng.uniform(360,750)); self.factor=float(self.rng.uniform(.68,.9))
    def step(self,dt,terrain):
        old=self.p.copy()
        if self.pause>0:
            self.pause=max(0.,self.pause-dt); self.v[:]=0; return
        self.until_rest-=dt
        if self.until_rest<=0:
            self.pause=float(self.rng.uniform(35,120)); self.until_rest=float(self.rng.uniform(350,850)); self.v[:]=0; return
        remaining=dt
        while remaining>1e-6:
            target=self.route[(self.index+1)%len(self.route)]; delta=target-self.p; dist=float(np.linalg.norm(delta))
            if dist<1e-6: self.index=(self.index+1)%len(self.route); continue
            u=delta/dist; slope=float(terrain.grad(self.p)@u)
            # Tobler, km/h -> m/s, factores de terreno/carga y fatiga hipotéticos.
            speed=np.clip(6*np.exp(-3.5*abs(slope+.05))/3.6*self.factor*(1-.18*min(self.moving_time/7200,1))*self.rng.uniform(.92,1.08),.25,1.65)
            travel=min(dist,speed*remaining); self.p+=u*travel; self.distance+=travel; remaining-=travel/speed
            if travel>=dist-1e-6: self.index=(self.index+1)%len(self.route)
        self.moving_time+=dt; self.v=(self.p-old)/dt
