import cirq
import pytest

from cirq_peephole.identities import RULES, Rule


@pytest.mark.parametrize("rule", RULES, ids=lambda r: r.name)
def test_rule_preserves_unitary(rule: Rule) -> None:
    """check if unitary of original pattern is equal to unitary of replacement"""
    q = cirq.LineQubit(0)
    original_circuit = cirq.Circuit(g(q) for g in rule.pattern)
    replacement_circuit = cirq.Circuit(g(q) for g in rule.replacement)
    original_unitary = original_circuit.unitary(qubits_that_should_be_present=[q])
    replacement_unitary = replacement_circuit.unitary(qubits_that_should_be_present=[q])
    cirq.testing.assert_allclose_up_to_global_phase(original_unitary, replacement_unitary, atol=1e-8)

@pytest.mark.parametrize("rule", RULES, ids=lambda r: r.name)
def test_rule_reduces_length(rule: Rule) -> None:
    """check if length of replacement is less than or equal to length of original pattern"""
    assert len(rule.replacement) <= len(rule.pattern)