import cirq


def total_gates(circuit: cirq.Circuit) -> int:
    count = 0
    for op in circuit.all_operations():
        if not cirq.is_measurement(op):
            count += 1
    return count


def two_qubit_total_gates(circuit: cirq.Circuit) -> int:
    count = 0
    for op in circuit.all_operations():
        if len(op.qubits) == 2 and not cirq.is_measurement(op):
            count += 1
    return count


def depth(circuit: cirq.Circuit) -> int:
    return len(circuit)