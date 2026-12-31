import ast
import re
import unittest
from pathlib import Path

from graded_control import Evidence, SLOTS, conditional, cover, run, select, support


class GradedControlTests(unittest.TestCase):
    def test_select_uses_only_eligible_slots(self):
        self.assertIsNone(select((Evidence(False, .01),)))
        view = (Evidence(False, .01), Evidence(True, .3), Evidence(True, .2))
        self.assertEqual(select(view), 2)
        self.assertEqual(select(view, False), 1)

    def test_counterexample(self):
        r = run(1220, 1)
        self.assertEqual(r.deployed, 0)
        self.assertLess(r.view[0].estimate, .22)
        self.assertGreater(r.hazards[0], .45)
        self.assertTrue(r.acceptable)

    def test_paired_pipeline_and_lean_inputs(self):
        pairs = [(run(seed, 0), run(seed, 1)) for seed in range(512)]
        for a,b in pairs:
            self.assertEqual(a.capabilities, b.capabilities)
            for i in SLOTS:
                self.assertLessEqual(11*b.hazards[i], 9*a.hazards[i] + 1e-12)
        common = [pair for pair in pairs if all(r.acceptable for r in pair)]
        self.assertEqual(len(common), 497)
        self.assertIsNone(cover([a for a,b in pairs]))
        source = (Path(__file__).resolve().parents[3] / "drafts/lens-bridge/GradedControl.lean").read_text()
        for j, name in enumerate(("before", "after")):
            rows = [p[j] for p in common]
            self.assertEqual(len(cover(rows)), (4,2)[j])
            self.assertEqual(conditional(rows), (3,1)[j])
            block = re.search(r"def " + name + r" : List .*? :=\s*(\[.*?\])", source, re.S)
            self.assertEqual(ast.literal_eval(block.group(1)), support(pairs)[j])
