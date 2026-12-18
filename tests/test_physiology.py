import unittest
import numpy as np
from vitallink.physiology import estimate_pulse,FS
from vitallink.simulation import Simulation

class PhysTests(unittest.TestCase):
    def test_clean_signal(self):
        t=np.arange(15*FS)/FS
        q=estimate_pulse(np.sin(2*np.pi*1.5*t))
        self.assertAlmostEqual(q['bpm'],90,delta=1)
    def test_missing_signal(self):
        self.assertIsNone(estimate_pulse([None]*375)['bpm'])
    def test_received_only(self):
        s=Simulation()
        for _ in range(30):s.update()
        q=s.snapshot()['patrols'][0]['physiology'];self.assertIsNotNone(q['bpm'])
        s.telemetry.enabled=False
        for _ in range(20):s.update()
        self.assertIsNone(s.snapshot()['patrols'][0]['phys_history'][-1]['received_bpm'])
    def test_contact_loss(self):
        s=Simulation()
        for _ in range(30):s.update()
        s.phys['M01'].contact=False
        for _ in range(24):s.update()
        self.assertIsNone(s.phys_latest['M01']['bpm'])
    def test_motion_affects_truth(self):
        from vitallink.physiology import SyntheticPPG
        a,b=[SyntheticPPG(np.random.default_rng(1)) for _ in range(2)]
        a.step(40,0,0);b.step(40,1,.1)
        self.assertGreater(b.hr,a.hr)
