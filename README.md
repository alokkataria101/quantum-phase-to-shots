# quantum-phase-to-shots

A clean, software-engineer-friendly guide and Qiskit example showing how manually set quantum phases ($\phi_1, \phi_2, \dots, \phi_n$) become visible in measurement shot counts.

## Why This Matters
Measuring a qubit right after a phase gate leaves output probabilities unchanged (`50/50` for one qubit, `25%` each for two qubits). Placing a second Hadamard (`H`) gate after the phase gate turns relative phase into measurable probability differences across shots.

## Circuit Pattern (Per Qubit)
1. `H` — put the qubit into superposition.
2. `P(phi)` — apply a manual phase angle `phi`.
3. `H` — interfere the paths so phase affects measurement outcomes.

## Formula
For an $n$-qubit system and bitstring $x_1 x_2 \dots x_n$:

$$P(x_1, x_2, \dots, x_n) = \prod_{k=1}^{n} \left[\cos^2\!\left(\frac{\phi_k}{2}\right)(1 - x_k) + \sin^2\!\left(\frac{\phi_k}{2}\right)x_k\right]$$

## Setup & Run
```bash
# Create a virtual environment
python3 -m venv .venv

# Activate the virtual environment
source .venv/bin/activate

# Install dependencies
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

# Run the demo
python phase_shots_demo.py
```

When finished, deactivate the virtual environment:

```bash
deactivate
```

## Sample Output

The shot counts vary between runs because the simulator samples measurement
outcomes without a fixed seed. The probabilities and expected counts remain
the same. One representative run:

```text
python phase_shots_demo.py

=== 1-Qubit | phases = [1.0472] | shots = 1000 ===
Bits   Formula P   Sim P       Expected Shots  Actual Shots
------------------------------------------------------------
0      0.7500      0.7500      750.0           757
1      0.2500      0.2500      250.0           243

=== 2-Qubit | phases = [1.0472, 2.0944] | shots = 1000 ===
Bits   Formula P   Sim P       Expected Shots  Actual Shots
------------------------------------------------------------
00     0.1875      0.1875      187.5           189
01     0.5625      0.5625      562.5           566
10     0.0625      0.0625      62.5            55
11     0.1875      0.1875      187.5           190
```

## Analysis

- For the one-qubit phase $\phi=\pi/3$, the formula and statevector both give
  probabilities of 0.75 for `0` and 0.25 for `1`. In 1,000 shots, the expected
  counts are 750 and 250; the sample above gives 757 and 243.
- For the two-qubit phases $\phi_1=\pi/3$ and $\phi_2=2\pi/3$, the outcomes
  have probabilities 0.1875 (`00`), 0.5625 (`01`), 0.0625 (`10`), and 0.1875
  (`11`). The actual counts fluctuate around their expected values because
  this is a finite sample.
- The formula and statevector columns agree on the exact probabilities; only
  the sampled counts vary. The simulator uses pseudorandom sampling, not a
  guarantee of true physical randomness. Quantum hardware measurements are
  needed for physically generated quantum randomness.
