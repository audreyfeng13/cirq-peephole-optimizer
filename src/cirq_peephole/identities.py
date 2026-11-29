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

# Pauli sandwiches (3 gates -> 1)
XYX_RULE = Rule(name="XYX to Y", pattern=(cirq.X, cirq.Y, cirq.X), replacement=(cirq.Y,), note="X Y X = -Y, equal to Y up to global phase")
YXY_RULE = Rule(name="YXY to X", pattern=(cirq.Y, cirq.X, cirq.Y), replacement=(cirq.X,), note="Y X Y = -X, equal to X up to global phase")
XZX_RULE = Rule(name="XZX to Z", pattern=(cirq.X, cirq.Z, cirq.X), replacement=(cirq.Z,), note="X Z X = -Z, equal to Z up to global phase")
ZXZ_RULE = Rule(name="ZXZ to X", pattern=(cirq.Z, cirq.X, cirq.Z), replacement=(cirq.X,), note="Z X Z = -X, equal to X up to global phase")
YZY_RULE = Rule(name="YZY to Z", pattern=(cirq.Y, cirq.Z, cirq.Y), replacement=(cirq.Z,), note="Y Z Y = -Z, equal to Z up to global phase")
ZYZ_RULE = Rule(name="ZYZ to Y", pattern=(cirq.Z, cirq.Y, cirq.Z), replacement=(cirq.Y,), note="Z Y Z = -Y, equal to Y up to global phase")

# Pauli products (2 gates -> 1)
XY_RULE = Rule(name="XY to Z", pattern=(cirq.X, cirq.Y), replacement=(cirq.Z,), note="X Y = iZ, equal to Z up to global phase")
YZ_RULE = Rule(name="YZ to X", pattern=(cirq.Y, cirq.Z), replacement=(cirq.X,), note="Y Z = iX, equal to X up to global phase")
ZY_RULE = Rule(name="ZY to X", pattern=(cirq.Z, cirq.Y), replacement=(cirq.X,), note="Z Y = -iX, equal to X up to global phase")
XZ_RULE = Rule(name="XZ to Y", pattern=(cirq.X, cirq.Z), replacement=(cirq.Y,), note="X Z = -iY, equal to Y up to global phase")
ZX_RULE = Rule(name="ZX to Y", pattern=(cirq.Z, cirq.X), replacement=(cirq.Y,), note="Z X = iY, equal to Y up to global phase")

# Hadamard conjugating Y (3 gates -> 1)
HYH_RULE = Rule(name="HYH to Y", pattern=(cirq.H, cirq.Y, cirq.H), replacement=(cirq.Y,), note="H Y H = -Y, equal to Y up to global phase")

BAD_RULE = Rule(name="BAD RULE", pattern = (cirq.H, cirq.H), replacement = (cirq.X,), note = "this rule is bad because it does not preserve unitary")

RULES: list[Rule] = [
    HH_RULE, XX_RULE, YY_RULE, ZZ_RULE, SS_RULE,
    HXH_RULE, HZH_RULE, TT_RULE, YX_RULE,
    XYX_RULE, YXY_RULE, XZX_RULE, ZXZ_RULE, YZY_RULE, ZYZ_RULE,
    XY_RULE, YZ_RULE, ZY_RULE, XZ_RULE, ZX_RULE,
    HYH_RULE,
]

