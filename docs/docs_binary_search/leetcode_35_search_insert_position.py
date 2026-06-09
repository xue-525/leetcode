"""
LeetCode 35 - 搜索插入位置（Search Insert Position）

升序无重复数组，返回 target 下标或应插入位置。
本质 = lower_bound（第一个 >= target 的位置）。
"""

from typing import List


# ---------------------------------------------------------------------------
# 方法一（最优）：二分查找左边界
# 时间 O(log n)，空间 O(1)
# ---------------------------------------------------------------------------
def search_insert(nums: List[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return lo


# ---------------------------------------------------------------------------
# 方法二（暴力/次优）：线性扫描
# 时间 O(n)，空间 O(1)
# ---------------------------------------------------------------------------
def search_insert_linear(nums: List[int], target: int) -> int:
    for i in range(len(nums)):
        if nums[i] >= target:
            return i
    return len(nums)


if __name__ == "__main__":
    cases = [
        ([1, 3, 5, 6], 5, 2),
        ([1, 3, 5, 6], 2, 1),
        ([1, 3, 5, 6], 7, 4),
        ([1, 3, 5, 6], 0, 0),
        ([], 1, 0),
    ]
    for nums, target, expected in cases:
        r1 = search_insert(nums, target)
        r2 = search_insert_linear(nums, target)
        status = "OK" if r1 == r2 == expected else "FAIL"
        print(f"{status} {nums} target={target} -> {r1}")
