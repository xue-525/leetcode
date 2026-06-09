"""
LeetCode 78 - 子集（Subsets）

无重复数组的幂集（2^n 个子集）。
示例：[1,2,3] -> 8 个子集
"""

from typing import List


# ---------------------------------------------------------------------------
# 方法一（最优）：回溯，start 控制组合不重复
# 时间 O(n*2^n)，空间 O(n)
# ---------------------------------------------------------------------------
def subsets(nums: List[int]) -> List[List[int]]:
    res: List[List[int]] = []
    path: List[int] = []

    def backtrack(start: int):
        res.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1)
            path.pop()

    backtrack(0)
    return res


# ---------------------------------------------------------------------------
# 方法二（最优变体）：迭代构造，子集数逐元素翻倍
# ---------------------------------------------------------------------------
def subsets_iter(nums: List[int]) -> List[List[int]]:
    res = [[]]
    for x in nums:
        res += [cur + [x] for cur in res]
    return res


# ---------------------------------------------------------------------------
# 方法三（暴力/次优）：二进制枚举
# 时间 O(n*2^n)，空间 O(n)
# ---------------------------------------------------------------------------
def subsets_bitmask(nums: List[int]) -> List[List[int]]:
    n = len(nums)
    res: List[List[int]] = []
    for mask in range(1 << n):
        subset = []
        for i in range(n):
            if mask & (1 << i):
                subset.append(nums[i])
        res.append(subset)
    return res


def normalize(lst):
    return sorted(sorted(s) for s in lst)


if __name__ == "__main__":
    cases = [[1, 2, 3], [0], []]
    for nums in cases:
        r1 = normalize(subsets(nums))
        r2 = normalize(subsets_iter(nums))
        r3 = normalize(subsets_bitmask(nums))
        ok = r1 == r2 == r3 and len(r1) == (1 << len(nums))
        print(f"{'OK' if ok else 'FAIL'} {nums} -> {len(r1)} 个子集")
