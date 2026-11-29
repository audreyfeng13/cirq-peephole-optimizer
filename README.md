# cirq-peephole-optimizer

Reduces gate counts in Cirq circuits by applying circuit identities from Lomont's "Quantum Circuit Identities." Equivalence-tested and benchmarked against Cirq's built-in single-qubit gate merger. 

## Overview

This project rewrites runs of single-qubit gates in Cirq circuits using verified circuit identities from Lomont's *Quantum Circuit Identities*, reducing gate count while preserving the circuit's unitary. Two-qubit gates and measurements act as barriers.

## Installation

```bash
git clone https://github.com/audreyfeng13/cirq-peephole-optimizer.git
cd cirq-peephole-optimizer
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Usage

```python
import cirq
from cirq_peephole.optimizer import optimize_circuit

q = cirq.LineQubit(0)
circuit = cirq.Circuit(cirq.H(q), cirq.H(q))
print(optimize_circuit(circuit))
```

## Optimization rules

Each rule is checked against the circuit's unitary (up to global phase) in the test suite.

| Pattern (time order) | Replacement | Why it holds |
|---|---|---|
| H, H | (none) | The Hadamard is its own inverse. |
| X, X | (none) | The Pauli-X gate is its own inverse. |
| Y, Y | (none) | The Pauli-Y gate is its own inverse. |
| Z, Z | (none) | The Pauli-Z gate is its own inverse. |
| S, S | Z | S = diag(1, i), so S² = diag(1, −1) = Z. |
| T, T | S | T = diag(1, e^{iπ/4}), so T² = diag(1, i) = S. T is non-Clifford, so this rule won't fire on Stim-compatible circuits. |
| H, X, H | Z | Conjugating by H swaps X and Z (Example 2 in Lomont 2003). |
| H, Z, H | X | The same conjugation, in the other direction. |
| H, Y, H | Y | Conjugating by H swaps X and Z and negates Y, and −Y equals Y up to global phase. |
| X, Y, X | Y | X anticommutes with Y, so the sandwich equals −Y, which is Y up to global phase (Example 1 in Lomont 2003). |
| Y, X, Y | X | Y anticommutes with X, so the sandwich equals −X, which is X up to global phase. |
| X, Z, X | Z | X anticommutes with Z, so the sandwich equals −Z, which is Z up to global phase. |
| Z, X, Z | X | Z anticommutes with X, so the sandwich equals −X, which is X up to global phase. |
| Y, Z, Y | Z | Y anticommutes with Z, so the sandwich equals −Z, which is Z up to global phase. |
| Z, Y, Z | Y | Z anticommutes with Y, so the sandwich equals −Y, which is Y up to global phase. |
| X, Y | Z | Two different Pauli gates multiply to the third, up to a factor of ±i (global phase). |
| Y, X | Z | Same as above. |
| Y, Z | X | Same as above. |
| Z, Y | X | Same as above. |
| X, Z | Y | Same as above. |
| Z, X | Y | Same as above. |

Rules come from Table 2 of Lomont, [*Quantum Circuit Identities*](https://arxiv.org/abs/quant-ph/0307111), with gate order reversed to match Cirq's time ordering.

## How it works

The optimizer traces the circuit, keeping a pending list of single-qubit gates per qubit. At each barrier (two-qubit gate or measurement), the optimizer applies the rules to all pending gates per qubit and writes the result into the optimized circuit, then clears the pending list. It keeps applying the rules until no rule applies. 
## Results


| Circuit | Gates (orig / ours / PhXZ) | 2-qubit gates (orig / ours / PhXZ) | Depth (orig / ours / PhXZ) |
|---|---|---|---|
| random_0 | 29 / 26 / 19 | 7 / 7 / 7 | 20 / 14 / 14 |
| random_1 | 28 / 20 / 9 | 3 / 3 / 3 | 20 / 11 / 8 |
| random_2 | 31 / 20 / 11 | 4 / 4 / 4 | 20 / 11 / 10 |
| random_3 | 30 / 23 / 17 | 7 / 7 / 7 | 20 / 12 / 12 |
| random_4 | 26 / 22 / 16 | 7 / 7 / 7 | 20 / 11 / 13 |
| ghz_5 | 5 / 5 / 5 | 4 / 4 / 4 | 5 / 5 / 5 |
| qft_4 | 32 / 32 / 27 | 12 / 12 / 12 | 21 / 21 / 18 |

The optimizer helped mildly with the random circuits' gates and depth: it reduced gate-count by as much as 810/31 gates and 9/20 depth. It did not change the count for any 2-qubit gates, which is the expected outcome as the identities and thus rules that we wrote only included single-qubit gates. Additionally, the optimizer did not affect gate-count for GHZ and QFT circuits, which is to be expected because they contain almost no repeated single-qubit gates, demonstrating that the optimizer does not affect circuits where no patterns can be matched. 

Baseline, `cirq.merge_single_qubit_gates_to_phxz`, reduces single-qubit gate-count more significantly than our optimizer because it merges runs into one generic parameterized `PhasedXZGate` without preserving Clifford structure, preventing easy transfer to Stim. Our optimizer also keeps them as standard, human-readable gates rather than parameterized gates like the baseline.

Reproduce with:

```bash
python benchmarks/run.py
```

## Testing

```bash
python -m pytest
mypy src tests
ruff check .
```

Tests cover each rule's unitary equivalence, the simplifier on gate lists, barrier behavior, and equivalence plus non-increasing gate count on random circuits.

## Limitations

- Single-qubit rules only; no multi-qubit identities yet.
- Fixed, hand-selected rule set (not the full 155 in the paper).
- No cost model: every rule shortens the gate count, but none account for hardware-specific gate costs.

## Next steps

- Two-qubit identities, such as H-CZ-H → CNOT.
- Stim-based check that rewrites preserve fault-tolerance behavior on error-correction circuits.

## Reference

C. Lomont, *Quantum Circuit Identities*, arXiv:quant-ph/0307111.
