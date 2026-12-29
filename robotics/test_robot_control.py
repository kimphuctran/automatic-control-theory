"""From this folder run python test_robot_control.py with NumPy and SciPy."""
import math
import unittest
import numpy as np
from scipy.linalg import expm
from robot_control import arm, balance, joint_map


class Checks(unittest.TestCase):
    def test_exact_hold_and_clipping(self):
        for m in (0., .5, 1.5):
            J = .12+.36*m
            for h in (.01, .04, .075):
                E = expm(h*np.array([[0, 1, 0], [0, -1/J, 1/J], [0, 0, 0]]))
                F, G, _, _ = joint_map(m, h)
                np.testing.assert_allclose(np.column_stack((F, G)), E[:2], atol=1e-14)
                for delay in (False, True):
                    r = arm(m, h, delay=delay)
                    np.testing.assert_allclose(r['q'][0], .25)
                    u = np.clip(r['request'], -12., 12.)
                    if delay:
                        u = np.r_[0., u[:-1]]
                    np.testing.assert_allclose(u, r['u'])
                    states = np.column_stack((r['q'], r['v']))
                    np.testing.assert_allclose(np.column_stack((states[:-1], u)) @ E[:2].T,
                                               states[1:], atol=1e-12)

    def test_without_saturation(self):
        for delay in (False, True):
            A = joint_map(delay=delay)[3]
            y = np.zeros(len(A))
            y[0] = .25
            r = arm(delay=delay, limit=math.inf)
            for q, v in zip(r['q'], r['v']):
                np.testing.assert_allclose([q, v], y[:2], atol=2e-11)
                y = A @ y
            self.assertEqual(len(r['u']), 50)

    def test_default_numbers(self):
        for delay, rho, clips, mm in ((0, .87799, 2, .03934), (1, 1.10757, 41, 19.27680)):
            r = arm(delay=delay)
            self.assertAlmostEqual(r['rho'], rho, places=5)
            self.assertEqual(r['clipped'], clips)
            self.assertAlmostEqual(1000*r['chord'][-1], mm, places=5)
        self.assertGreater(arm(g=4.5)['rho'], 1)
        self.assertLess(arm(h=.01, delay=True)['rho'], 1)

    def test_divergent_mode_from_full_pendulum(self):
        # Independent propagation with physical position and velocity.
        for v, d in ((.30, 0.), (.33, 0.), (.30, .010)):
            r = balance(v=v, d=d)
            F = expm((.30+d)*np.array([[0., 1.], [9., 0.]]))
            state = np.array([.10, v])
            for i, foot in enumerate(r['foot']):
                state = F @ state - [foot, 0.]
                self.assertAlmostEqual(state[0]+state[1]/3, r['z'][i+1], places=9)
        self.assertAlmostEqual(balance()['z'][-1], .0000835, places=7)
        self.assertAlmostEqual(balance(v=.33)['z'][-1], .6074325, places=7)
        self.assertAlmostEqual(balance(d=.01)['z'][-1], .6658992, places=7)

    def test_strict_boundary_and_jitter(self):
        r = balance(d=[0., .01]*6)
        radius = .30/(math.exp(.93)-1)
        self.assertAlmostEqual(r['basin'], radius)
        self.assertIsNone(balance(gain=0.)['basin'])
        for sign in (-1, 1):
            t = balance(x=sign*radius, v=0., d=.01, steps=1)
            self.assertAlmostEqual(t['z'][1], sign*radius)
        self.assertTrue(np.all(np.diff(np.abs(balance(v=.28, d=[0., .01]*6)['z'])) < 0))
        self.assertEqual(len(balance(d=.01)['foot']), 5)


if __name__ == '__main__':
    unittest.main()
