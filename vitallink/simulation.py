"""Orquestación: verdad, mediciones, estimación local, central, métricas."""
from collections import deque
import numpy as np
from .config import CONFIG
from .terrain import Terrain
from .mobility import Patrol,ROUTES
from .ranging import Anchor,TWR
from .estimator import EKF
from .controller import Periodic
from .telemetry import Telemetry
from .physiology import SyntheticPPG, estimate_pulse

class Simulation:
    def __init__(self,cfg=CONFIG,provider=TWR,estimator=EKF,policy=Periodic):
        self.cfg=cfg; self.terrain=Terrain(cfg); self.t=0.; self.rng=np.random.default_rng(cfg.seed)
        self.anchors=[Anchor(f'A{i+1:02}',np.array(p,dtype=float)) for i,p in enumerate([(-850,-620),(800,-650),(760,750),(-850,680)])]
        self.gateway=np.array([0.,-740]); self.patrols=[Patrol(f'M{i+1:02}',np.array(r,dtype=float),np.random.default_rng(cfg.seed+i+10)) for i,r in enumerate(ROUTES)]
        self.ranging=provider(self.terrain,cfg,np.random.default_rng(cfg.seed+100)); self.est={p.id:estimator(self.terrain,cfg) for p in self.patrols}; self.policy=policy(cfg.ranging_period); self.telemetry=Telemetry(cfg,np.random.default_rng(cfg.seed+200),self.gateway)
        self.phys={p.id:SyntheticPPG(np.random.default_rng(cfg.seed+300+i)) for i,p in enumerate(self.patrols)}; self.phys_hist={p.id:deque(maxlen=500) for p in self.patrols}; self.phys_latest={}; self.phys_errors=[]; self.phys_received=0; self.phys_valid=0; self.phys_truth={p.id:{} for p in self.patrols}
        self.last_range={p.id:-1e9 for p in self.patrols}; self.last_tx={p.id:-1e9 for p in self.patrols}; self.last_fix={p.id:None for p in self.patrols}; self.measurements={p.id:[] for p in self.patrols}; self.hist={p.id:deque(maxlen=500) for p in self.patrols}; self.errors={p.id:[] for p in self.patrols}; self.rows=[]; self.total=0; self.valid=0; self.fresh=0; self.update(initial=True)
    def update(self,initial=False):
        dt=0 if initial else self.cfg.dt
        self.t+=dt
        for p in self.patrols:
            e=self.est[p.id]
            if dt:p.step(dt,self.terrain); e.predict(dt); p.battery=max(0.,p.battery-dt*.00028)
            speed=float(np.linalg.norm(p.v)); slope=float(self.terrain.grad(p.p)@p.v/speed) if speed>0 else 0.
            self.phys[p.id].step(dt,speed,slope)
            if self.policy.due(self.t,self.last_range[p.id],e.ellipse()):
                ms=self.ranging.measure(p.p,self.anchors); self.measurements[p.id]=ms; self.last_range[p.id]=self.t
                if e.correct(ms):self.last_fix[p.id]=self.t
                p.battery=max(0.,p.battery-.001*len(ms))
            xy=e.x[:2].tolist() if e.x is not None else None
            err=float(np.linalg.norm(e.x[:2]-p.p)) if xy is not None else None
            if err is not None:self.errors[p.id].append(err); self.valid+=1
            self.total+=1
            age=self.t-self.last_fix[p.id] if self.last_fix[p.id] is not None else None
            if age is not None and age<=30:self.fresh+=1
            ms=self.measurements[p.id]; status='Sin estimación' if xy is None else ('Degradado' if age>30 or len(ms)<3 else 'Normal')
            packet={'id':p.id,'timestamp':self.t,'xy':xy,'ellipse':e.ellipse(),'speed':float(np.linalg.norm(e.x[2:])) if xy is not None else None,'battery':p.battery,'status':status,'fix_age':age,'ranges':[{'id':m.anchor,'distance':m.value,'latency':m.latency} for m in ms],'sos':p.sos}
            if self.t-self.last_tx[p.id]>=self.cfg.telemetry_period or p.sos and not self.telemetry.latest.get(p.id,{}).get('sos'):
                packet['ppg']=self.phys[p.id].measurement()
                self.phys_truth[p.id][self.t]=self.phys[p.id].hr
                self.telemetry.send(self.t,p.p,packet); self.last_tx[p.id]=self.t
            self.hist[p.id].append({'t':self.t,'truth':p.p.tolist(),'estimate':xy,'error':err})
            self.rows.append({'t_s':self.t,'patrol':p.id,'true_e_m':float(p.p[0]),'true_n_m':float(p.p[1]),'est_e_m':xy[0] if xy else None,'est_n_m':xy[1] if xy else None,'error_m':err,'references':len(ms),'fix_age_s':age,'nis':e.last_nis,'battery_pct':p.battery})
        self.telemetry.receive(self.t)
        for p in self.patrols:
            c=self.telemetry.latest.get(p.id)
            prev=self.phys_latest.get(p.id)
            if c and (prev is None or c['timestamp']>prev['timestamp']):
                pulse=estimate_pulse(c['ppg']); pulse['timestamp']=c['timestamp']
                pulse['samples']=c['ppg']; self.phys_latest[p.id]=pulse
                self.phys_received+=1
                ref=self.phys_truth[p.id].get(c['timestamp'])
                if pulse['bpm'] is not None and ref is not None:
                    self.phys_errors.append(pulse['bpm']-ref); self.phys_valid+=1
                # Mantener solo marcas recientes de referencia para comparar paquetes.
                self.phys_truth[p.id]={t:v for t,v in self.phys_truth[p.id].items() if t>=self.t-60}
            latest=self.phys_latest.get(p.id)
            self.phys_hist[p.id].append({'t':self.t,'truth_bpm':self.phys[p.id].hr,
                'received_bpm':latest['bpm'] if latest and self.t-latest['timestamp']<=45 else None,
                'packet_t':latest['timestamp'] if latest else None})
            row=next(r for r in reversed(self.rows[-len(self.patrols):]) if r['patrol']==p.id)
            row.update({'pulse_truth_bpm':self.phys[p.id].hr,'pulse_received_bpm':latest['bpm'] if latest else None,
                'pulse_packet_age_s':self.t-latest['timestamp'] if latest else None,'pulse_quality':latest['quality'] if latest else None,
                'ppg_contact_simulated':self.phys[p.id].contact})
    def snapshot(self):
        all_errors=[x for a in self.errors.values() for x in a]; pat=[]
        for p in self.patrols:
            c=self.telemetry.latest.get(p.id); h=list(self.hist[p.id]); es=self.errors[p.id]
            pat.append({'id':p.id,'truth':p.p.tolist(),'true_speed':float(np.linalg.norm(p.v)),'altitude':float(self.terrain.elevation(*p.p)),'distance':p.distance,'resting':p.pause>0,'sos':p.sos,'central':c,'age':self.t-c['timestamp'] if c else None,'history':h,'rmse':float(np.sqrt(np.mean(np.square(es)))) if es else None,'local_estimate':h[-1]['estimate'],'local_error':h[-1]['error'],'physiology':self.phys_latest.get(p.id),'phys_history':list(self.phys_hist[p.id]),'ppg_contact':self.phys[p.id].contact})
        return {'t':self.t,'patrols':pat,'anchors':[{'id':a.id,'xy':a.p.tolist(),'enabled':a.enabled} for a in self.anchors],'gateway':self.gateway.tolist(),'telemetry_enabled':self.telemetry.enabled,'metrics':{'rmse':float(np.sqrt(np.mean(np.square(all_errors)))) if all_errors else None,'mae':float(np.mean(all_errors)) if all_errors else None,'p95':float(np.percentile(all_errors,95)) if all_errors else None,'availability':100*self.fresh/max(1,self.total),'estimate_exists':100*self.valid/max(1,self.total),'pdr':100*self.telemetry.delivered/max(1,self.telemetry.sent),'range_success':100*self.ranging.received/max(1,self.ranging.attempts),'mean_ranging_latency':float(np.mean([m.latency for ms in self.measurements.values() for m in ms])) if any(self.measurements.values()) else None,'mean_latency':float(np.mean(self.telemetry.latencies)) if self.telemetry.latencies else None},'seed':self.cfg.seed,'phys_metrics':{'mae_bpm':float(np.mean(np.abs(self.phys_errors))) if self.phys_errors else None,'rmse_bpm':float(np.sqrt(np.mean(np.square(self.phys_errors)))) if self.phys_errors else None,'valid_pct':100*self.phys_valid/max(1,self.phys_received),'received':self.phys_received}}
