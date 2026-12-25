"""Run offline with Python 3.9+: python3 examples/recovery_order.py

Map each service to the services it needs first. A name appearing only
as a prerequisite is treated as a service with no dependencies.
"""

from graphlib import CycleError, TopologicalSorter


def recovery_order(dependencies):
    try:
        return list(TopologicalSorter(dependencies).static_order())
    except CycleError as error:
        # graphlib reports prerequisite -> dependent; show "needs" instead.
        cycle = " -> ".join(reversed(error.args[1]))
        raise ValueError(f"Circular dependency (needs): {cycle}") from error


if __name__ == "__main__":
    plan = {"web": ["api"], "api": ["database"], "database": []}
    # Try setting plan["database"] = ["web"] to see the cycle.
    try:
        print("Restore first to last:", " -> ".join(recovery_order(plan)))
    except ValueError as error:
        raise SystemExit(str(error))
