"""Enlace de telemetría independiente del ranging, con cola y pérdidas simuladas."""
import heapq
import numpy as np
class Telemetry:
    def __init__(self,cfg,rng,gateway):self.cfg=cfg; self.rng=rng; self.gateway=np.asarray(gateway); self.pending=[]; self.seq=0; self.sent=0; self.delivered=0; self.latest={}; self.latencies=[]; self.enabled=True
    def send(self,t,p,packet):
        self.sent+=1; d=np.linalg.norm(p-self.gateway)
        if not self.enabled or d>self.cfg.telemetry_limit or self.rng.random()>.96-.18*(d/self.cfg.telemetry_limit)**2: return
        latency=float(self.rng.uniform(.25,2.5)); self.seq+=1; heapq.heappush(self.pending,(t+latency,self.seq,packet,latency))
    def receive(self,t):
        while self.pending and self.pending[0][0]<=t:
            at,_,packet,latency=heapq.heappop(self.pending); self.delivered+=1; self.latencies.append(latency)
            old=self.latest.get(packet['id']);
            if old is None or packet['timestamp']>=old['timestamp']: self.latest[packet['id']]={**packet,'arrival':at,'latency':latency}
