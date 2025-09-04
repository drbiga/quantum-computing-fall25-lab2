"""
Task 1: Initialize a state with 2 Qubits, apply $X$ and $X^2$ gates respectively. The final state should look as follows:

```bash
Quantum state:
|10⟩: 1.000
```
"""

from state import State, run


def run_task():
    """Execute Task 1"""
    s = State(2)
    s.x(0)
    print(s)
    s.x(0)
    print(s)
    s.measure_all()
    print(s)
    print("-" * 40)
    print(run(s, shots=int(1e4)))
