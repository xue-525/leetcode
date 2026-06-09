"""
LeetCode 560 - 和为 K 的子数组（Subarray Sum Equals K）

给你一个整数数组 nums 和一个整数 k，请你统计并返回该数组中和为 k 的子数组
的个数。子数组是数组中元素连续的非空序列。

示例：nums = [1, 1, 1], k = 2 -> 2（[1,1] 出现两次）

注意：数组含负数，所以不能用滑动窗口（窗口和不单调）。
"""

from collections import defaultdict
from typing import List


# ---------------------------------------------------------------------------
# 最优解：前缀和 + 哈希表
# 时间复杂度 O(n)，空间复杂度 O(n)
# ---------------------------------------------------------------------------
def subarray_sum(nums: List[int], k: int) -> int:
    # prefix_count[s] = 前缀和等于 s 出现过的次数
    # 初始放入 {0: 1}，表示"空前缀"的和为 0，已出现 1 次
    prefix_count = defaultdict(int)
    prefix_count[0] = 1

    cur_sum = 0     # 当前位置的前缀和
    count = 0

    for x in nums:
        cur_sum += x
        # 若存在前缀和为 cur_sum - k，则那一段到当前的子数组之和恰为 k
        count += prefix_count[cur_sum - k]
        # 把当前前缀和登记，供后续位置查询
        prefix_count[cur_sum] += 1

    return count


if __name__ == "__main__":
    cases = [
        ([1, 1, 1], 2, 2),
        ([1, 2, 3], 3, 2),          # [1,2] 和 [3]
        ([1, -1, 0], 0, 3),         # 含负数与 0
        ([3, 4, 7, 2, -3, 1, 4, 2], 7, 4),
        ([1], 0, 0),
        ([-1, -1, 1], 0, 1),        # [-1,1]
    ]
    for nums, k, expected in cases:
        got = subarray_sum(nums, k)
        status = "OK" if got == expected else "FAIL"
        print(f"{status} nums={nums} k={k} -> {got}")
