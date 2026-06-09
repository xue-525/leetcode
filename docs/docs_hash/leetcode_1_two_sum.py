"""
LeetCode 1 - 两数之和（Two Sum）

给定一个整数数组 nums 和一个目标值 target，请在数组中找出和为 target 的
那两个整数，并返回它们的数组下标。

假设每种输入只会对应一个答案，且同一个元素不能使用两遍。
"""

from typing import List


# ---------------------------------------------------------------------------
# 最优解：一次遍历 + 哈希表（空间换时间）
# 时间复杂度 O(n)，空间复杂度 O(n)
# ---------------------------------------------------------------------------
def two_sum(nums: List[int], target: int) -> List[int]:
    seen = {}                       # 值 -> 下标，记录已经走过的数
    for i, x in enumerate(nums):
        need = target - x           # 当前数还差多少才能凑成 target
        if need in seen:            # 互补数之前出现过 -> 找到答案
            return [seen[need], i]
        seen[x] = i                 # 没找到就把当前数记下来，供后面的数查询
    return []                       # 题目保证有解，正常不会走到这里


if __name__ == "__main__":
    cases = [
        ([2, 7, 11, 15], 9, [0, 1]),
        ([3, 2, 4], 6, [1, 2]),
        ([3, 3], 6, [0, 1]),        # 重复元素
        ([-1, -2, -3, -4, -5], -8, [2, 4]),  # 负数
    ]
    for nums, target, expected in cases:
        got = two_sum(nums, target)
        status = "OK" if got == expected else "FAIL"
        print(f"{status} nums={nums} target={target} -> {got}")
