from dataclasses import dataclass

import cirq


@dataclass
class Rule:
    name: str
    pattern: tuple[cirq.Gate, ...]
    replacement: tuple[cirq.Gate, ...]
    note: str = ""

HH_RULE = Rule(name="HH to I", pattern = (cirq.H, cirq.H), replacement = (cirq.I,), note = "two Hadamard gates cancel each other out and become an identity matrix")

RULES: list[Rule] = [
    HH_RULE 
]


