"""
Task 4: Verify H^2 = I on 2 Qubits
"""

from state import State, run


def run_task():
    s = State(1)
    # Verifying H2 identity on |0>
    print(s)
    s.h(0)
    print(s)
    s.h(0)
    print(s)
    # Verifying H2 identity on |1>
    print("-" * 40)
    s.x(0)
    print(s)
    s.h(0)
    print(s)
    s.h(0)
    print(s)
    s.measure_all()
    print(s)
    print("-" * 40)
    print(run(s, shots=int(1e4)))
