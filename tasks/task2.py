"""
Task 2: Apply Hadamard gate on a qubit and see the output.
"""

from state import State, run


def run_task():
    s = State(1)
    print(s)
    s.h(0)
    print(s)
    s.measure_all()
    print(s)
    print("-" * 40)
    print(run(s, shots=int(1e4)))
