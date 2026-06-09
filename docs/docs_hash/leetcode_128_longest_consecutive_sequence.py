"""
LeetCode 128 - 最长连续序列（Longest Consecutive Sequence）

给定一个未排序的整数数组 nums，找出数字连续的最长序列（不要求序列元素在原
数组中连续）的长度。

要求设计并实现时间复杂度为 O(n) 的算法。

示例：nums = [100, 4, 200, 1, 3, 2]，最长连续序列是 [1, 2, 3, 4]，长度 4。
"""

from typing import List


# ---------------------------------------------------------------------------
# 最优解：哈希集合 + 只从"序列起点"向右扩展
# 时间复杂度 O(n)，空间复杂度 O(n)
# ---------------------------------------------------------------------------
def longest_consecutive(nums: List[int]) -> int:
    num_set = set(nums)             # 去重 + 提供 O(1) 的存在性查询
    longest = 0

    for x in num_set:
        # 关键剪枝：只有当 x 是某条连续序列的"起点"时才向右数，
        # 即 x-1 不存在。否则 x 会在以 x-1 为起点时被数到，避免重复计算。
        if x - 1 not in num_set:
            length = 1
            cur = x
            while cur + 1 in num_set:   # 不断向右扩展
                cur += 1
                length += 1
            longest = max(longest, length)

    return longest


if __name__ == "__main__":
    cases = [
        ([100, 4, 200, 1, 3, 2], 4),
        ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),   # 含重复的 0
        ([], 0),                                 # 空数组
        ([1, 1, 1], 1),                          # 全重复
        ([9, 1, 4, 7, 3, -1, 0, 5, 8, -1, 6], 7),  # -1,0,1 ... 含负数
    ]
    for nums, expected in cases:
        got = longest_consecutive(nums)
        status = "OK" if got == expected else "FAIL"
        print(f"{status} nums={nums} -> {got}")
