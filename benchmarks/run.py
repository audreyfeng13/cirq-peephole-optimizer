import itertools
from pathlib import Path

import cirq

from cirq_peephole.metrics import depth, total_gates, two_qubit_total_gates
from cirq_peephole.optimizer import optimize_circuit

GATE_DOMAIN: dict[cirq.Gate, int] = {
    cirq.H: 1,
    cirq.X: 1,
    cirq.Y: 1,
    cirq.Z: 1,
    cirq.S: 1,
    cirq.T: 1,
    cirq.CNOT: 2,
}


def build_circuits() -> dict[str, cirq.Circuit]:
    circuits: dict[str, cirq.Circuit] = {}

    qubits = cirq.LineQubit.range(3)
    for seed in range(5):
        circuits[f"random_{seed}"] = cirq.testing.random_circuit(
            qubits, n_moments=20, op_density=0.8, gate_domain=GATE_DOMAIN, random_state=seed
        )

    ghz_qubits = cirq.LineQubit.range(5)
    ghz = cirq.Circuit(cirq.H(ghz_qubits[0]))
    for control, target in itertools.pairwise(ghz_qubits):
        ghz.append(cirq.CNOT(control, target))
    circuits["ghz_5"] = ghz

    qft_qubits = cirq.LineQubit.range(4)
    circuits["qft_4"] = cirq.Circuit(cirq.decompose(cirq.qft(*qft_qubits)))

    return circuits


def check_equivalent(a: cirq.Circuit, b: cirq.Circuit, qubits: list[cirq.Qid]) -> None:
    cirq.testing.assert_allclose_up_to_global_phase(
        a.unitary(qubits_that_should_be_present=qubits),
        b.unitary(qubits_that_should_be_present=qubits),
        atol=1e-8,
    )


def triple(metric: "callable", versions: tuple[cirq.Circuit, ...]) -> str:  # type: ignore[valid-type]
    return " / ".join(str(metric(c)) for c in versions)


def main() -> None:
    lines = [
        (
            "| Circuit | Gates (orig / ours / PhXZ) | 2-qubit gates (orig / ours / PhXZ) "
            "| Depth (orig / ours / PhXZ) |"
        ),
        "|---|---|---|---|",
    ]
    for name, original in build_circuits().items():
        ours = optimize_circuit(original)
        baseline = cirq.merge_single_qubit_gates_to_phxz(original)

        qubits = sorted(original.all_qubits())
        check_equivalent(original, ours, qubits)
        check_equivalent(original, baseline, qubits)

        versions = (original, ours, baseline)
        lines.append(
            f"| {name} | {triple(total_gates, versions)} "
            f"| {triple(two_qubit_total_gates, versions)} | {triple(depth, versions)} |"
        )

    table = "\n".join(lines)
    print(table)
    (Path(__file__).parent / "results.md").write_text(table + "\n")


if __name__ == "__main__":
    main()