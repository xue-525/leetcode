"""
LeetCode 153 - 寻找旋转排序数组中的最小值

无重复升序数组旋转后求最小值。二分：中点与右端点比较。
示例：[3,4,5,1,2] -> 1
"""

from typing import List


# ---------------------------------------------------------------------------
# 方法一（最优）：二分，与右端点比较
# 时间 O(log n)，空间 O(1)
# ---------------------------------------------------------------------------
def find_min(nums: List[int]) -> int:
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1
        else:
            hi = mid
    return nums[lo]


# ---------------------------------------------------------------------------
# 方法二（暴力/次优）：线性扫描取最小
# 时间 O(n)，空间 O(1)
# ---------------------------------------------------------------------------
def find_min_linear(nums: List[int]) -> int:
    best = nums[0]
    for v in nums:
        if v < best:
            best = v
    return best


if __name__ == "__main__":
    cases = [
        ([3, 4, 5, 1, 2], 1),
        ([4, 5, 6, 7, 0, 1, 2], 0),
        ([11, 13, 15, 17], 11),
        ([2, 1], 1),
        ([1], 1),
    ]
    for nums, expected in cases:
        r1 = find_min(nums)
        r2 = find_min_linear(nums)
        status = "OK" if r1 == r2 == expected else "FAIL"
        print(f"{status} {nums} -> {r1}")
