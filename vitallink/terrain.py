"""Marco local georreferenciado. Relieve y recorridos deliberadamente sintéticos."""
import math
import numpy as np
from .config import CONFIG

class Terrain:
    def __init__(self, cfg=CONFIG): self.cfg=cfg
    def geo(self, p):
        return [self.cfg.origin_lat + float(p[1])/111195,
                self.cfg.origin_lon + float(p[0])/(111195*math.cos(math.radians(self.cfg.origin_lat)))]
    def xy(self, lat, lon):
        return [(lon-self.cfg.origin_lon)*111195*math.cos(math.radians(self.cfg.origin_lat)),(lat-self.cfg.origin_lat)*111195]
    def elevation(self, x, y):
        # Superficie suave de ejemplo, no DEM. Pendientes, lomas y valle.
        return (1180 + 0.035*np.asarray(y) + 75*np.exp(-((x+650)**2/380**2+(y-430)**2/500**2))
                + 115*np.exp(-((x-430)**2/430**2+(y+380)**2/390**2))
                + 22*np.sin(np.asarray(x)/260)*np.cos(np.asarray(y)/210)
                - 24*np.exp(-((np.asarray(x)-0.27*np.asarray(y))/220)**2))
    def grad(self,p):
        x,y=p; d=1.
        return np.array([(self.elevation(x+d,y)-self.elevation(x-d,y))/(2*d),(self.elevation(x,y+d)-self.elevation(x,y-d))/(2*d)])
    def obstruction(self, p, a, h1=1.6, h2=5.):
        p,a=np.asarray(p),np.asarray(a); t=np.linspace(.04,.96,25)
        q=p[None,:]+t[:,None]*(a-p)[None,:]
        z1=self.elevation(*p)+h1; z2=self.elevation(*a)+h2
        return max(0.,float(np.max(self.elevation(q[:,0],q[:,1])-((1-t)*z1+t*z2))))
    def map_data(self):
        x=np.linspace(-self.cfg.half_width,self.cfg.half_width,81); y=np.linspace(-self.cfg.half_height,self.cfg.half_height,63)
        X,Y=np.meshgrid(x,y)
        return {'bounds':[-self.cfg.half_width,-self.cfg.half_height,self.cfg.half_width,self.cfg.half_height], 'origin':[self.cfg.origin_lat,self.cfg.origin_lon], 'elevation':self.elevation(X,Y).round(1).tolist(),'landmarks':[{'name':'Paso Tromen (referencia geográfica aproximada)','xy':[0,0]}], 'note':'Relieve y rutas sintéticos; coordenadas de referencia aproximadas. No es cartografía operativa.'}
