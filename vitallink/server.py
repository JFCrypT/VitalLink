import asyncio,csv,io,json
from contextlib import asynccontextmanager
from pathlib import Path
from dataclasses import replace
from fastapi import FastAPI,WebSocket,WebSocketDisconnect,HTTPException
from fastapi.responses import FileResponse,StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from .config import CONFIG
from .simulation import Simulation
from .mobility import ROUTES
ROOT=Path(__file__).resolve().parent.parent
sim=Simulation(); running=True; speed=20; lock=asyncio.Lock()
async def clock():
    while True:
        await asyncio.sleep(.25)
        async with lock:
            if running:
                # 1x = 1 simulated second per wall second; accumulate fractional steps.
                clock.credit+=speed*.25
                while clock.credit>=sim.cfg.dt:
                    sim.update(); clock.credit-=sim.cfg.dt
clock.credit=0.
@asynccontextmanager
async def lifespan(app):
    task=asyncio.create_task(clock()); yield; task.cancel()
    try: await task
    except asyncio.CancelledError: pass
app=FastAPI(title='VitalLink Simulation',lifespan=lifespan)
app.mount('/static',StaticFiles(directory=ROOT/'static'),name='static')
@app.get('/')
async def home():return FileResponse(ROOT/'static'/'index.html')
@app.get('/api/map')
async def map_data():
    local=ROOT/'data'/'cartografia.geojson'
    return {**sim.terrain.map_data(),'routes':ROUTES,'geojson':json.loads(local.read_text(encoding='utf-8')) if local.is_file() else None}
@app.get('/api/state')
async def state():
    async with lock:return {**sim.snapshot(),'running':running,'speed':speed}
class Command(BaseModel):
    action:str
    value:int|None=None
    target:str|None=None
@app.post('/api/control')
async def control(cmd:Command):
    global sim,running,speed
    async with lock:
        if cmd.action=='pause':running=False
        elif cmd.action=='start':running=True
        elif cmd.action=='reset':
            if cmd.value is not None and not 0<=cmd.value<=999999:raise HTTPException(400,'Semilla fuera de rango')
            sim=Simulation(replace(CONFIG,seed=cmd.value if cmd.value is not None else CONFIG.seed)); clock.credit=0.
        elif cmd.action=='speed' and cmd.value in [1,5,20,60,120]:speed=cmd.value
        elif cmd.action=='anchor':
            a=next((a for a in sim.anchors if a.id==cmd.target),None)
            if a is None:raise HTTPException(404,'Estación inexistente')
            a.enabled=not a.enabled
        elif cmd.action=='gateway':sim.telemetry.enabled=not sim.telemetry.enabled
        elif cmd.action=='contact':
            if cmd.target not in sim.phys:raise HTTPException(404,'Móvil inexistente')
            f=sim.phys[cmd.target]; f.contact=not f.contact
        elif cmd.action=='sos':
            p=next((p for p in sim.patrols if p.id==cmd.target),None)
            if p is None:raise HTTPException(404,'Patrulla inexistente')
            p.sos=not p.sos; sim.last_tx[p.id]=-1e9
        else:raise HTTPException(400,'Comando inválido')
        return {'ok':True}
@app.get('/api/export.csv')
async def export():
    async with lock:
        f=io.StringIO(); w=csv.DictWriter(f,fieldnames=list(sim.rows[0])); w.writeheader(); w.writerows(sim.rows)
    return StreamingResponse(iter([f.getvalue()]),media_type='text/csv',headers={'Content-Disposition':'attachment; filename=vitallink.csv'})
@app.websocket('/ws')
async def ws(websocket:WebSocket):
    await websocket.accept()
    try:
        while True:
            async with lock: data={**sim.snapshot(),'running':running,'speed':speed}
            await websocket.send_json(data); await asyncio.sleep(.7)
    except (WebSocketDisconnect,RuntimeError):pass
