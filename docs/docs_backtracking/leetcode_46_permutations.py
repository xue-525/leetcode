"""
LeetCode 46 - 全排列（Permutations）

无重复数组的所有排列。回溯三部曲：选择 -> 递归 -> 撤销。
示例：[1,2,3] -> 6 个排列
"""

from itertools import permutations
from typing import List


# ---------------------------------------------------------------------------
# 方法一（最优）：回溯模板 + used 标记
# 时间 O(n*n!)，空间 O(n)
# ---------------------------------------------------------------------------
def permute(nums: List[int]) -> List[List[int]]:
    n = len(nums)
    res: List[List[int]] = []
    path: List[int] = []
    used = [False] * n

    def backtrack():
        if len(path) == n:
            res.append(path[:])
            return
        for i in range(n):
            if used[i]:
                continue
            used[i] = True
            path.append(nums[i])
            backtrack()
            path.pop()
            used[i] = False

    backtrack()
    return res


# ---------------------------------------------------------------------------
# 方法二（暴力/次优）：调库 itertools.permutations
# ---------------------------------------------------------------------------
def permute_lib(nums: List[int]) -> List[List[int]]:
    return [list(p) for p in permutations(nums)]


if __name__ == "__main__":
    cases = [[1, 2, 3], [0, 1], [1], []]
    for nums in cases:
        r1 = sorted(permute(nums))
        r2 = sorted(permute_lib(nums))
        status = "OK" if r1 == r2 and len(r1) == max(1, __import__("math").factorial(len(nums))) else "FAIL"
        print(f"{status} {nums} -> {len(r1)} 个排列")
