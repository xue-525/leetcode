"""
LeetCode 17 - 电话号码的字母组合

九宫格键盘数字 -> 字母集合，求所有字母组合（笛卡尔积）。
示例：digits="23" -> 9 个组合
"""

from itertools import product
from typing import List

MAPPING = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
           '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}


# ---------------------------------------------------------------------------
# 方法一（最优）：回溯
# 时间 O(4^n * n)，空间 O(n)
# ---------------------------------------------------------------------------
def letter_combinations(digits: str) -> List[str]:
    if not digits:
        return []
    res: List[str] = []
    path: List[str] = []

    def backtrack(idx: int):
        if idx == len(digits):
            res.append(''.join(path))
            return
        for ch in MAPPING[digits[idx]]:
            path.append(ch)
            backtrack(idx + 1)
            path.pop()

    backtrack(0)
    return res


# ---------------------------------------------------------------------------
# 方法二（次优）：迭代累积
# ---------------------------------------------------------------------------
def letter_combinations_iter(digits: str) -> List[str]:
    if not digits:
        return []
    combos = ['']
    for d in digits:
        combos = [prefix + ch for prefix in combos for ch in MAPPING[d]]
    return combos


# ---------------------------------------------------------------------------
# 方法三（次优）：itertools.product 笛卡尔积
# ---------------------------------------------------------------------------
def letter_combinations_product(digits: str) -> List[str]:
    if not digits:
        return []
    pools = [MAPPING[d] for d in digits]
    return [''.join(p) for p in product(*pools)]


if __name__ == "__main__":
    cases = [
        ("23", 9),
        ("", 0),
        ("2", 3),
        ("79", 16),
    ]
    for digits, expected_len in cases:
        r1 = sorted(letter_combinations(digits))
        r2 = sorted(letter_combinations_iter(digits))
        r3 = sorted(letter_combinations_product(digits))
        ok = r1 == r2 == r3 and len(r1) == expected_len
        print(f"{'OK' if ok else 'FAIL'} '{digits}' -> {len(r1)} 个")
