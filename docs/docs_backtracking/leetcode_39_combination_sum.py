"""
LeetCode 39 - 组合总和（Combination Sum）

无重复正整数，元素可重复选，求和为 target 的所有组合。
示例：candidates=[2,3,6,7], target=7 -> [[2,2,3],[7]]
"""

from typing import List


# ---------------------------------------------------------------------------
# 方法一（最优）：排序 + 剪枝回溯
# ---------------------------------------------------------------------------
def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    candidates.sort()
    res: List[List[int]] = []
    path: List[int] = []

    def backtrack(start: int, remain: int):
        if remain == 0:
            res.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remain:
                break
            path.append(candidates[i])
            backtrack(i, remain - candidates[i])
            path.pop()

    backtrack(0, target)
    return res


# ---------------------------------------------------------------------------
# 方法二（暴力/次优）：无排序无 break 剪枝
# ---------------------------------------------------------------------------
def combination_sum_naive(candidates: List[int], target: int) -> List[List[int]]:
    res: List[List[int]] = []
    path: List[int] = []

    def backtrack(start: int, remain: int):
        if remain == 0:
            res.append(path[:])
            return
        if remain < 0:
            return
        for i in range(start, len(candidates)):
            path.append(candidates[i])
            backtrack(i, remain - candidates[i])
            path.pop()

    backtrack(0, target)
    return res


def normalize(lst):
    return sorted(sorted(c) for c in lst)


if __name__ == "__main__":
    cases = [
        ([2, 3, 6, 7], 7, [[2, 2, 3], [7]]),
        ([2, 3, 5], 8, [[2, 2, 2, 2], [2, 3, 3], [3, 5]]),
        ([2], 1, []),
    ]
    for cand, target, expected in cases:
        r1 = normalize(combination_sum(cand[:], target))
        r2 = normalize(combination_sum_naive(cand[:], target))
        ok = r1 == r2 == normalize(expected)
        print(f"{'OK' if ok else 'FAIL'} {cand} target={target} -> {r1}")
