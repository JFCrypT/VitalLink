"""PPG sintética: banco educativo; no modelo clínico ni firmware de radio.
Generación independiente de la cinemática, acoplada por velocidad y pendiente.
"""
from collections import deque
import numpy as np
from scipy.signal import periodogram

FS = 25
WINDOW = 15

class SyntheticPPG:
    def __init__(self, rng):
        self.rng = rng
        self.baseline = float(rng.uniform(64, 79))
        self.hr = self.baseline
        self.phase = 0.
        self.motion_phase = 0.
        self.samples = deque(maxlen=FS*WINDOW)
        self.contact = True

    def step(self, dt, speed, slope):
        n = round(dt*FS)
        for _ in range(n):
            target = self.baseline + 32*speed + 24*min(abs(slope), .5)
            self.hr += (target-self.hr)/(FS*28)
            self.phase = (self.phase+2*np.pi*self.hr/(60*FS))%(2*np.pi)
            self.motion_phase = (self.motion_phase+2*np.pi*(1.1+.55*speed)/FS)%(2*np.pi)
            sig = .8*np.sin(self.phase)+.18*np.sin(2*self.phase+.5)
            motion = .20*speed*np.sin(self.motion_phase) + .12*speed*self.rng.normal()
            value = sig+motion+.10*self.rng.normal()
            self.samples.append(float(value) if self.contact else None)

    def measurement(self):
        return list(self.samples)


def estimate_pulse(samples):
    """Estimador espectral de referencia. Calidad = concentración espectral,
    no confianza clínica ni probabilidad de exactitud.
    """
    if len(samples)<FS*8 or any(x is None for x in samples):
        return {'bpm':None,'quality':None,'status':'Sin ventana válida'}
    x=np.asarray(samples, dtype=float)
    f,p=periodogram(x,fs=FS,window='hann',nfft=2048,detrend='constant')
    band=(f>=.65)&(f<=3.5)
    ff,pp=f[band],p[band]
    if not np.any(pp>0):return {'bpm':None,'quality':None,'status':'Sin señal'}
    k=int(np.argmax(pp)); peak=ff[k]
    quality=float(pp[np.abs(ff-peak)<=.13].sum()/pp.sum())
    return {'bpm':float(peak*60) if quality>=.35 else None,'quality':quality,
            'status':'Estimación disponible' if quality>=.35 else 'Señal ambigua'}
