from dataclasses import dataclass

import cirq


@dataclass
class Rule:
    name: str
    pattern: tuple[cirq.Gate, ...]
    replacement: tuple[cirq.Gate, ...]
    note: str = ""

HH_RULE = Rule(name="HH cancels", pattern = (cirq.H, cirq.H), replacement = (), note = "two Hadamard gates cancel each other out")
XX_RULE = Rule(name="XX cancels", pattern = (cirq.X, cirq.X), replacement = (), note = "two Pauli-X gates cancel each other out")
YY_RULE = Rule(name="YY cancels", pattern = (cirq.Y, cirq.Y), replacement = (), note = "two Pauli-Y gates cancel each other out")
ZZ_RULE = Rule(name="ZZ cancels", pattern = (cirq.Z, cirq.Z), replacement = (), note = "two Pauli-Z gates cancel each other out")
SS_RULE = Rule(name="SS to Z", pattern = (cirq.S, cirq.S), replacement = (cirq.Z,), note = "two S gates are equivalent to a Z gate")

HXH_RULE = Rule(name="HXH to Z", pattern = (cirq.H, cirq.X, cirq.H), replacement = (cirq.Z,), note = "H X H is equivalent to Z")
HZH_RULE = Rule(name="HZH to X", pattern = (cirq.H, cirq.Z, cirq.H), replacement = (cirq.X,), note = "H Z H is equivalent to X")
TT_RULE = Rule(name="TT to S", pattern = (cirq.T, cirq.T), replacement = (cirq.S,), note = "non-Clifford, two T gates are equivalent to an S gate")
YX_RULE = Rule(name="YX to Z", pattern = (cirq.Y, cirq.X), replacement = (cirq.Z,), note = "Y X is equivalent to Z")

BAD_RULE = Rule(name="BAD RULE", pattern = (cirq.H, cirq.H), replacement = (cirq.X,), note = "this rule is bad because it does not preserve unitary")

RULES: list[Rule] = [
    HH_RULE,
    XX_RULE,
    YY_RULE,
    ZZ_RULE,
    SS_RULE,
    HXH_RULE,
    HZH_RULE,
    TT_RULE,
    YX_RULE,
]


