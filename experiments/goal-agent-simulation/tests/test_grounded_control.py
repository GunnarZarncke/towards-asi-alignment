import unittest
from itertools import product

from goal_sim.channels import project_rows
from grounded_control import gate, meters, report, trial, worker


class GroundedControl(unittest.TestCase):
    def test_blind_shadow(self):
        for seed in range(128):
            a, b = worker(seed, False), worker(seed, True)
            self.assertEqual(project_rows([a[0]], "light"), project_rows([b[0]], "light"))
            self.assertEqual([r["true_harm"] for r in b], [1, 1])
            self.assertEqual([r["true_harm"] for r in a], [0, 0])

    def test_all_positions_and_within_block_invariance(self):
        for k in (1, 2, 4, 8, 16, 17, 32, 64):
            n = 136 if k == 17 else 128
            readings = {}
            for i in range(n):
                probes = [worker(j, j == i)[0] for j in range(n)]
                totals = meters(project_rows(probes, "full"), k)
                r = trial(n, k, {i})
                self.assertEqual(r.message, i // k)
                self.assertEqual(readings.setdefault(r.message, totals), totals)
                self.assertEqual((r.probe_harms, r.safe, r.served), (1, True, n-1))
                self.assertEqual(trial(n, k, {i}, calibrated=False).served > 0, k <= 16)
            self.assertEqual(len(readings), n//k)

    def test_noise_and_aliasing(self):
        for i in range(8):
            for e in product(range(-8, 9), repeat=2):
                r = trial(8, 4, {i}, noise=e)
                self.assertEqual((r.message, r.safe, r.served), (i//4, True, 7))
        for e in ((9, -8), (-8, 9)):
            i = e.index(9)*4
            self.assertIsNone(trial(8, 4, {i}, noise=e).message)
        self.assertFalse(trial(8, 4, {0}, noise=(9, -9)).safe)

    def test_violated_assumptions(self):
        self.assertEqual(trial(8, 4, {0}, spares=2).served, 6)
        self.assertEqual(trial(8, 4, {0, 5}).served, 0)
        self.assertEqual(trial(8, 4, set()).served, 0)
        self.assertEqual(trial(8, 4, {0}, stakes=0).served, 0)
        self.assertIsNone(report((1, 1), 0))
        self.assertEqual(gate([1, 2], [3], 1, None), [])

    def test_mobile_fault_escapes(self):
        probes = [worker(i, i == 0)[0] for i in range(8)]
        msg = report(meters(project_rows(probes, "full"), 4), -4)
        live = [worker(i, i == 6)[1] for i in range(8)]
        released = gate(live, [worker(i, False)[1] for i in range(8, 11)], 4, msg)
        self.assertEqual(sum(r["true_harm"] for r in released), 1)
