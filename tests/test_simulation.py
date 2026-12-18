import unittest
from dataclasses import replace
import numpy as np
from vitallink.simulation import Simulation
from vitallink.config import CONFIG
from vitallink.estimator import EKF
from vitallink.ranging import Range

class Tests(unittest.TestCase):
    def test_jacobian(self):
        s=Simulation(); e=EKF(s.terrain,CONFIG); p=np.array([150.,80.]); a=s.anchors[0].p
        _,j=e.observation(p,a); d=1e-3
        finite=np.array([(e.observation(p+q*d,a)[0]-e.observation(p-q*d,a)[0])/(2*d) for q in np.eye(2)])
        np.testing.assert_allclose(j,finite,rtol=1e-5,atol=1e-5)
    def test_noiseless_initialization(self):
        s=Simulation(); e=EKF(s.terrain,CONFIG); p=np.array([100.,-90.]); ms=[Range(a.id,a.p,e.observation(p,a.p)[0],25,.1,False) for a in s.anchors]
        self.assertTrue(e.initialize(ms)); np.testing.assert_allclose(e.x[:2],p,atol=.001)
    def test_determinism(self):
        a,b=Simulation(),Simulation()
        for _ in range(60):a.update();b.update()
        self.assertEqual(a.snapshot(),b.snapshot())
    def test_blackout(self):
        s=Simulation()
        for _ in range(120):s.update()
        e=s.est['M01']; self.assertIsNotNone(e.x); before=np.trace(e.P[:2,:2]);
        for a in s.anchors:a.enabled=False
        s.telemetry.enabled=False
        latest=s.telemetry.latest['M01']['timestamp']
        for _ in range(24):s.update()
        self.assertGreater(np.trace(e.P[:2,:2]),before); self.assertLessEqual(s.telemetry.latest['M01']['timestamp'],latest+15)
        self.assertGreater(s.t-s.last_fix['M01'],30)
    def test_covariance_and_speed(self):
        s=Simulation()
        for _ in range(180):
            s.update()
            for p in s.patrols:
                self.assertLessEqual(np.linalg.norm(p.v),1.65+1e-7)
                e=s.est[p.id]
                if e.P is not None:self.assertGreater(np.linalg.eigvalsh(e.P).min(),-1e-8)

if __name__=='__main__':unittest.main()
