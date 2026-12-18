"""Ensayo reproducible sin servidor web."""
import argparse,json,csv
from dataclasses import replace
from pathlib import Path
from vitallink.config import CONFIG
from vitallink.simulation import Simulation
p=argparse.ArgumentParser();p.add_argument('--minutes',type=float,default=60);p.add_argument('--seed',type=int,default=42);p.add_argument('--csv',type=Path);a=p.parse_args()
if a.minutes<=0 or a.seed<0:p.error('Minutos positivos y semilla no negativa')
s=Simulation(replace(CONFIG,seed=a.seed))
for _ in range(round(a.minutes*60/s.cfg.dt)):s.update()
print(json.dumps({'seed':a.seed,'duration_s':s.t,'metrics':s.snapshot()['metrics'],'phys_metrics':s.snapshot()['phys_metrics']},indent=2))
if a.csv:
    with a.csv.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(s.rows[0]));w.writeheader();w.writerows(s.rows)
