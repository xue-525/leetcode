"""
LeetCode 33 - 搜索旋转排序数组（Search in Rotated Sorted Array）

无重复升序数组旋转后查 target。每次二分判断哪半有序再决定方向。
示例：[4,5,6,7,0,1,2], target=0 -> 4
"""

from typing import List


# ---------------------------------------------------------------------------
# 方法一（最优）：一次二分，判有序半
# 时间 O(log n)，空间 O(1)
# ---------------------------------------------------------------------------
def search(nums: List[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1


# ---------------------------------------------------------------------------
# 方法二（暴力/次优）：线性扫描
# 时间 O(n)，空间 O(1)
# ---------------------------------------------------------------------------
def search_linear(nums: List[int], target: int) -> int:
    for i, v in enumerate(nums):
        if v == target:
            return i
    return -1


if __name__ == "__main__":
    cases = [
        ([4, 5, 6, 7, 0, 1, 2], 0, 4),
        ([4, 5, 6, 7, 0, 1, 2], 3, -1),
        ([1], 0, -1),
        ([1], 1, 0),
        ([5, 1, 3], 5, 0),
    ]
    for nums, target, expected in cases:
        r1 = search(nums, target)
        r2 = search_linear(nums, target)
        status = "OK" if r1 == r2 == expected else "FAIL"
        print(f"{status} {nums} target={target} -> {r1}")
