#!/usr/bin/env python3
"""New Macau Mark Six statistics helpers.

Zodiac mapping, wave colours, and frequency analysis over historical draws.
Statistics only: every draw is independent and random; past frequency does
not change future probability, and this module makes no predictions.
"""
from collections import Counter

# 2026 zodiac mapping (number -> zodiac), as used by the history space.
ZODIAC_2026 = {}
for _zodiac, _nums in {
    "马": [1, 13, 25, 37, 49], "蛇": [2, 14, 26, 38], "龙": [3, 15, 27, 39],
    "兔": [4, 16, 28, 40], "虎": [5, 17, 29, 41], "牛": [6, 18, 30, 42],
    "鼠": [7, 19, 31, 43], "猪": [8, 20, 32, 44], "狗": [9, 21, 33, 45],
    "鸡": [10, 22, 34, 46], "猴": [11, 23, 35, 47], "羊": [12, 24, 36, 48],
}.items():
    for _n in _nums:
        ZODIAC_2026[_n] = _zodiac

RED = {1,2,7,8,12,13,18,19,23,24,29,30,34,35,40,45,46}
BLUE = {3,4,9,10,14,15,20,25,26,31,36,37,41,42,47,48}
# remaining numbers are green


def zodiac(number: int) -> str:
    if not 1 <= number <= 49:
        raise ValueError("number must be 1..49")
    return ZODIAC_2026[number]


def wave(number: int) -> str:
    if not 1 <= number <= 49:
        raise ValueError("number must be 1..49")
    return "red" if number in RED else "blue" if number in BLUE else "green"


def frequency(draws):
    """Count number, zodiac and wave occurrences across draws.

    draws: iterable of sequences of 7 numbers (6 main + special).
    """
    numbers, zodiacs, waves = Counter(), Counter(), Counter()
    for draw in draws:
        if len(draw) != 7:
            raise ValueError("each draw must contain exactly 7 numbers")
        for n in draw:
            numbers[n] += 1
            zodiacs[zodiac(n)] += 1
            waves[wave(n)] += 1
    return {"numbers": numbers, "zodiacs": zodiacs, "waves": waves}


def hot_numbers(draws, top=10):
    return frequency(draws)["numbers"].most_common(top)


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--demo", action="store_true", help="run on two sample draws")
    args = ap.parse_args()
    if args.demo:
        sample = [[34,36,38,20,23,40,13],[46,15,49,4,41,32,2]]
        stats = frequency(sample)
        print("zodiacs:", dict(stats["zodiacs"]))
        print("waves:", dict(stats["waves"]))
        print("hot:", hot_numbers(sample, 5))
