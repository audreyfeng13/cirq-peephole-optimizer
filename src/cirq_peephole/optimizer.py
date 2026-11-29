import cirq

from cirq_peephole.identities import RULES


def _simplify_gates_once(gates: list[cirq.Gate]) -> list[cirq.Gate]:
    """applies first matched rule at each position in one pass through gates"""
    simplified_gates: list[cirq.Gate] = []
    i = 0
    while i < len(gates):
        matched = False
        for rule in RULES:
            pattern_length = len(rule.pattern)
            if gates[i : i + pattern_length] == list(rule.pattern):
                simplified_gates.extend(rule.replacement)
                i += pattern_length
                matched = True
                break
        if not matched:
            simplified_gates.append(gates[i])
            i += 1
    return simplified_gates


def simplify_gates(gates: list[cirq.Gate]) -> list[cirq.Gate]:
    """repeat single pass until nothing changes"""
    current = list(gates)
    while True:
        result = _simplify_gates_once(current)
        if result == current:
            return result
        current = result


def optimize_circuit(circuit: cirq.Circuit) -> cirq.Circuit:
    """simplify runs of single-qubit gates"""
    pending: dict[cirq.Qid, list[cirq.Gate]] = {}
    optimized = cirq.Circuit()

    def flush(q: cirq.Qid) -> None:
        for gate in simplify_gates(pending.get(q, [])):
            optimized.append(gate(q))
        pending[q] = []

    for op in circuit.all_operations():
        if len(op.qubits) == 1 and op.gate is not None and not cirq.is_measurement(op):
            pending.setdefault(op.qubits[0], []).append(op.gate)
        else:
            for q in op.qubits:
                flush(q)
            optimized.append(op)

    for q in list(pending):
        flush(q)
    return optimized