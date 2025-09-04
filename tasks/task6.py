"""
Task 6: Similar to task 5, create a state with equal probabilities of |000⟩ and |111⟩ in superposition.
"""

from state import State, run


def run_task():
    s = State(3)
    s.h(0)
    print(s)
    s.cx(0, 1)
    print(s)
    s.cx(0, 2)
    print(s)
    print("-" * 40)
    s.measure_all()
    print(s)
    print("-" * 40)
    print(run(s, shots=int(1e4)))
