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
