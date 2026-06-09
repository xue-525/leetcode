"""
LeetCode 34 - 在排序数组中查找元素的第一个和最后一个位置

可能含重复，返回 target 的 [first, last]，不存在返回 [-1,-1]。
两次 lower_bound 二分。
"""

from typing import List


# ---------------------------------------------------------------------------
# 方法一（最优）：两次二分（lower_bound 复用）
# 时间 O(log n)，空间 O(1)
# ---------------------------------------------------------------------------
def search_range(nums: List[int], target: int) -> List[int]:
    def lower_bound(x: int) -> int:
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < x:
                lo = mid + 1
            else:
                hi = mid
        return lo

    first = lower_bound(target)
    if first == len(nums) or nums[first] != target:
        return [-1, -1]
    last = lower_bound(target + 1) - 1
    return [first, last]


# ---------------------------------------------------------------------------
# 方法二（暴力/次优）：线性扫描
# 时间 O(n)，空间 O(1)
# ---------------------------------------------------------------------------
def search_range_linear(nums: List[int], target: int) -> List[int]:
    first = last = -1
    for i in range(len(nums)):
        if nums[i] == target:
            if first == -1:
                first = i
            last = i
    return [first, last]


if __name__ == "__main__":
    cases = [
        ([5, 7, 7, 8, 8, 10], 8, [3, 4]),
        ([5, 7, 7, 8, 8, 10], 6, [-1, -1]),
        ([], 0, [-1, -1]),
        ([1], 1, [0, 0]),
        ([2, 2], 2, [0, 1]),
    ]
    for nums, target, expected in cases:
        r1 = search_range(nums, target)
        r2 = search_range_linear(nums, target)
        status = "OK" if r1 == r2 == expected else "FAIL"
        print(f"{status} {nums} target={target} -> {r1}")
