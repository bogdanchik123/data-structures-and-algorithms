"""ЛР-01. Анализ сложности. Вариант 10, seed=40."""
from __future__ import annotations
import random, statistics, time
from typing import Iterable

def array_sum(values: Iterable[int]) -> int:
    total = 0
    for value in values: total += value
    return total

def array_max(values: list[int]) -> int:
    if not values: raise ValueError("max() arg is an empty sequence")
    best = values[0]
    for value in values[1:]:
        if value > best: best = value
    return best

def equal_pairs(values: list[int]) -> int:
    """Число пар индексов i<j с равными значениями; O(n^2)."""
    count = 0
    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            if values[i] == values[j]: count += 1
    return count

def binary_power(base: int, exponent: int, modulus: int | None = None) -> int:
    """Итеративное двоичное возведение в степень; exponent >= 0."""
    if exponent < 0: raise ValueError("exponent must be non-negative")
    if modulus is not None and modulus <= 0: raise ValueError("modulus must be positive")
    result = 1
    factor = base if modulus is None else base % modulus
    power = exponent
    while power:
        if power & 1:
            result *= factor
            if modulus is not None: result %= modulus
        factor *= factor
        if modulus is not None: factor %= modulus
        power >>= 1
    return result if modulus is None else result % modulus

def median_seconds(fn, repeats=7):
    fn()
    samples=[]
    for _ in range(repeats):
        start=time.perf_counter(); fn(); samples.append(time.perf_counter()-start)
    return statistics.median(samples)

def self_check():
    cases=[[],[1],[2,2,2],[-3,0,8],list(range(20))]
    for a in cases:
        if array_sum(a)!=sum(a): raise RuntimeError("array_sum mismatch")
        if a and array_max(a)!=max(a): raise RuntimeError("array_max mismatch")
        expected=sum(1 for i in range(len(a)) for j in range(i+1,len(a)) if a[i]==a[j])
        if equal_pairs(a)!=expected: raise RuntimeError("equal_pairs mismatch")
    for b in range(-5,6):
        for e in range(10):
            if binary_power(b,e,97)!=pow(b,e,97): raise RuntimeError("power mismatch")
    rng=random.Random(40)
    for _ in range(300):
        a=[rng.randint(-5,5) for _ in range(rng.randrange(30))]
        if array_sum(a)!=sum(a) or (a and array_max(a)!=max(a)): raise RuntimeError("random mismatch")
    return "OK"

if __name__=="__main__":
    print("variant=10 seed=40", self_check())
