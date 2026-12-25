import unittest

from recovery_order import recovery_order


class RecoveryOrderTests(unittest.TestCase):
    def test_shared_prerequisite(self):
        plan = {"web": ["api", "worker"], "api": ["db"], "worker": ["db"]}
        order = recovery_order(plan)
        self.assertCountEqual(order, ["web", "api", "worker", "db"])
        for service, prerequisites in plan.items():
            for prerequisite in prerequisites:
                self.assertLess(order.index(prerequisite), order.index(service))

    def test_cycle_even_with_an_independent_service(self):
        plan = {"cache": [], "web": ["api"], "api": ["db"], "db": ["web"]}
        with self.assertRaisesRegex(ValueError, "Circular dependency") as caught:
            recovery_order(plan)
        path = str(caught.exception).split(": ")[1].split(" -> ")
        self.assertEqual(path[0], path[-1])
        self.assertCountEqual(path[:-1], ["web", "api", "db"])
        for service, prerequisite in zip(path, path[1:]):
            self.assertIn(prerequisite, plan[service])

    def test_self_dependency(self):
        with self.assertRaisesRegex(ValueError, "api -> api"):
            recovery_order({"api": ["api"]})
