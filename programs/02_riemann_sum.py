"""Compare left, right and midpoint Riemann sums for sin(x) on [0, pi]."""

from __future__ import annotations

import math


def riemann_sum(kind: str, intervals: int) -> float:
    start, end = 0.0, math.pi
    width = (end - start) / intervals
    total = 0.0
    for index in range(intervals):
        left = start + index * width
        right = left + width
        sample = {"left": left, "right": right, "midpoint": (left + right) / 2}[kind]
        total += math.sin(sample) * width
    return total


if __name__ == "__main__":
    print("Integral of sin(x) on [0, pi]; exact value = 2")
    print("n       left          midpoint      right")
    for intervals in (4, 8, 32, 128):
        values = [riemann_sum(kind, intervals) for kind in ("left", "midpoint", "right")]
        print(f"{intervals:<5}  {values[0]:>10.6f}  {values[1]:>12.6f}  {values[2]:>10.6f}")
    print("\nQuestion for the log: how does the error change when n is multiplied by 4?")
