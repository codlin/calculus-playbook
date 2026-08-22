"""A small Newton-method lab for the derivative/application weeks."""

from __future__ import annotations

import math


def f(x: float) -> float:
    """Equation whose root we want to approximate: cos(x) - x = 0."""

    return math.cos(x) - x


def derivative(x: float) -> float:
    return -math.sin(x) - 1.0


def newton(x0: float, steps: int = 8) -> list[tuple[int, float, float]]:
    rows = []
    x = x0
    for step in range(steps + 1):
        rows.append((step, x, f(x)))
        slope = derivative(x)
        if abs(slope) < 1e-12:
            break
        x -= f(x) / slope
    return rows


if __name__ == "__main__":
    print("Newton iteration for cos(x) - x = 0")
    print("step     x                  residual")
    for step, x, residual in newton(0.5):
        print(f"{step:>4}  {x:> .14f}  {residual:> .3e}")
    print("\nInterpretation: each step uses the tangent line to move closer to the root.")
