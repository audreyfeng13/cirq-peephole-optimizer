from collections.abc import Sequence

import cirq
import pytest

from cirq_peephole.optimizer import optimize_circuit, simplify_gates


@pytest.mark.parametrize(
    "gates, expected",
    [
        ([cirq.H, cirq.H], []),
        ([cirq.H, cirq.X, cirq.H], [cirq.Z]),
        ([cirq.X, cirq.H, cirq.H, cirq.X], []),
        ([cirq.S, cirq.S, cirq.S, cirq.S], []),
        ([cirq.X, cirq.H], [cirq.X, cirq.H]),
        ([cirq.Y, cirq.X], [cirq.Z]),
    ],
)
def test_simplify_gates(gates: list[cirq.Gate], expected: list[cirq.Gate]) -> None:
    assert simplify_gates(gates) == expected


def test_simplify_gates_does_not_modify_input() -> None:
    gates: list[cirq.Gate] = [cirq.H, cirq.H]
    simplify_gates(gates)
    assert gates == [cirq.H, cirq.H]


def _op_count(circuit: cirq.Circuit) -> int:
    return sum(1 for _ in circuit.all_operations())


def _assert_equivalent(a: cirq.Circuit, b: cirq.Circuit, qubits: Sequence[cirq.Qid]) -> None:
    cirq.testing.assert_allclose_up_to_global_phase(
        a.unitary(qubits_that_should_be_present=qubits),
        b.unitary(qubits_that_should_be_present=qubits),
        atol=1e-8,
    )


def test_adjacent_h_gates_cancel() -> None:
    q = cirq.LineQubit(0)
    circuit = cirq.Circuit(cirq.H(q), cirq.H(q))
    assert _op_count(optimize_circuit(circuit)) == 0


def test_two_qubit_gate_blocks_rewrite() -> None:
    q0, q1 = cirq.LineQubit.range(2)
    circuit = cirq.Circuit(
        cirq.H(q0),
        cirq.CNOT(q0, q1),
        cirq.H(q0),
        cirq.measure(q0, q1, key="m"),
    )
    optimized = optimize_circuit(circuit)
    assert list(optimized.all_operations()) == list(circuit.all_operations())


@pytest.mark.parametrize("seed", range(10))
def test_random_circuits(seed: int) -> None:
    qubits = cirq.LineQubit.range(3)
    gate_domain: dict[cirq.Gate, int] = {cirq.H: 1, cirq.X: 1, cirq.S: 1, cirq.CNOT: 2}
    circuit = cirq.testing.random_circuit(
        qubits, n_moments=8, op_density=0.8, gate_domain=gate_domain, random_state=seed
    )
    optimized = optimize_circuit(circuit)
    _assert_equivalent(circuit, optimized, qubits)
    assert _op_count(optimized) <= _op_count(circuit)
    assert _op_count(optimize_circuit(optimized)) == _op_count(optimized)