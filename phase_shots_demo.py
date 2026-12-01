import math
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector


def formula_probabilities(phis: list[float]) -> dict[str, float]:
    """Compute exact bitstring probabilities P(x1...xn) from phase angles."""
    n = len(phis)
    probs: dict[str, float] = {}

    for i in range(2**n):
        bitstring = format(i, f"0{n}b")
        prob = 1.0
        for idx, bit_char in enumerate(bitstring):
            bit = int(bit_char)
            angle = phis[idx] / 2.0
            factor = math.sin(angle) ** 2 if bit == 1 else math.cos(angle) ** 2
            prob *= factor
        probs[bitstring] = prob

    return probs


def build_circuit(phis: list[float]) -> QuantumCircuit:
    """Build H -> P(phi) -> H for n qubits aligned with left-to-right bits."""
    n = len(phis)
    # Qiskit prints bitstrings as |q_{n-1} ... q_0>, so map index k -> n - 1 - k
    qubits = [n - 1 - k for k in range(n)]

    qc = QuantumCircuit(n)
    qc.h(qubits)
    for k, q_idx in enumerate(qubits):
        qc.p(phis[k], q_idx)
    qc.h(qubits)
    return qc


def compare_with_shots(label: str, phis: list[float], shots: int = 1000) -> None:
    """Print formula probabilities, exact statevector probabilities, and shot counts."""
    qc = build_circuit(phis)
    sv = Statevector.from_instruction(qc)

    expected_probs = formula_probabilities(phis)
    sim_probs = sv.probabilities_dict()
    counts = sv.sample_counts(shots=shots, seed=42)

    print(f"\n=== {label} | phases = {[round(float(p), 4) for p in phis]} | shots = {shots} ===")
    print(f"{'Bits':<6} {'Formula P':<11} {'Sim P':<11} {'Expected Shots':<15} {'Actual Shots':<13}")
    print("-" * 60)

    for bitstring in sorted(expected_probs.keys()):
        fp = expected_probs[bitstring]
        sp = float(sim_probs.get(bitstring, 0.0))
        exp_shots = fp * shots
        act_shots = counts.get(bitstring, 0)
        print(f"{bitstring:<6} {fp:<11.4f} {sp:<11.4f} {exp_shots:<15.1f} {act_shots:<13d}")


def main() -> None:
    # 1-qubit example
    compare_with_shots("1-Qubit", [np.pi / 3], shots=1000)

    # 2-qubit example
    compare_with_shots("2-Qubit", [np.pi / 3, 2 * np.pi / 3], shots=1000)


if __name__ == "__main__":
    main()