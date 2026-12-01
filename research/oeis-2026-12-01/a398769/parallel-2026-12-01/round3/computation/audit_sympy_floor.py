"""Reproduce and audit the installed PythonMPQ floor issue exactly."""
from fractions import Fraction
from math import floor
from pathlib import Path
import json
import sympy
from sympy import QQ

checks = []
for numerator,denominator in [(10**50+2,3),(-(10**50+2),3),
                              (2**200+1,7),(-(2**200+1),7),(1,2),(-1,2)]:
    value = QQ(numerator,denominator)
    ordinary = floor(value)
    exact = int(value.numerator)//int(value.denominator)
    assert exact == floor(Fraction(numerator,denominator))
    checks.append(dict(numerator=str(numerator),denominator=denominator,
                       math_floor=str(ordinary),exact_floor=str(exact),
                       math_floor_correct=ordinary == exact))
result = dict(sympy_version=sympy.__version__,rational_type=str(QQ.dtype),checks=checks,
              conclusion="The installed PythonMPQ backend may round through float in math.floor. The isolated LLL worker replaces this helper with exact numerator//denominator; it keeps all reduction assertions.")
Path("sympy-floor-audit.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
