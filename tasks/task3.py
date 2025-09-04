"""
Task 3: Apply Hadamard gate on two qubits and see the output
"""

from state import State, run


def run_task():
    s = State(2)
    print(s)
    s.h(0)
    print(s)
    s.measure_all()
    print(s)
    print("-" * 40)
    print(run(s, shots=int(1e4)))
