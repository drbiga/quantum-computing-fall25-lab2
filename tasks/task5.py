"""
Task 5: Prepare a state using Hadamard and CX gates equal probabilities of |00⟩ and |11⟩ in superposition.
"""

from state import State, run


def run_task():
    s = State(2)
    print(s)
    s.h(0)
    print(s)
    s.cx(0, 1)
    print(s)
    s.measure_all()
    print(s)
    print("-" * 40)
    print(run(s, shots=int(1e4)))
