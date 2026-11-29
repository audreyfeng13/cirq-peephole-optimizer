import cirq
import pytest

from cirq_peephole.optimizer import simplify_gates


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