"""
LeetCode 4 - 寻找两个正序数组的中位数

要求 O(log(m+n))。在较短数组上二分"分割线"。
示例：[1,3],[2] -> 2.0 ；[1,2],[3,4] -> 2.5
"""

from typing import List


# ---------------------------------------------------------------------------
# 方法一（最优）：分割线二分，O(log(min(m,n)))，O(1) 空间
# ---------------------------------------------------------------------------
def find_median_sorted_arrays(nums1: List[int], nums2: List[int]) -> float:
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1
    m, n = len(nums1), len(nums2)
    half = (m + n + 1) // 2
    lo, hi = 0, m
    while lo <= hi:
        i = (lo + hi) // 2
        j = half - i
        L1 = nums1[i - 1] if i > 0 else float('-inf')
        R1 = nums1[i] if i < m else float('inf')
        L2 = nums2[j - 1] if j > 0 else float('-inf')
        R2 = nums2[j] if j < n else float('inf')

        if L1 <= R2 and L2 <= R1:
            if (m + n) % 2 == 1:
                return float(max(L1, L2))
            return (max(L1, L2) + min(R1, R2)) / 2
        elif L1 > R2:
            hi = i - 1
        else:
            lo = i + 1
    return 0.0


# ---------------------------------------------------------------------------
# 方法二（暴力/次优）：归并后取中位数，O(m+n) 时间与空间
# ---------------------------------------------------------------------------
def find_median_merge(nums1: List[int], nums2: List[int]) -> float:
    merged = []
    i = j = 0
    while i < len(nums1) and j < len(nums2):
        if nums1[i] <= nums2[j]:
            merged.append(nums1[i]); i += 1
        else:
            merged.append(nums2[j]); j += 1
    merged.extend(nums1[i:])
    merged.extend(nums2[j:])
    n = len(merged)
    mid = n // 2
    if n % 2 == 1:
        return float(merged[mid])
    return (merged[mid - 1] + merged[mid]) / 2


if __name__ == "__main__":
    cases = [
        ([1, 3], [2], 2.0),
        ([1, 2], [3, 4], 2.5),
        ([], [1], 1.0),
        ([1, 3, 5, 7], [2, 4, 6], 4.0),
        ([0, 0], [0, 0], 0.0),
    ]
    for a, b, expected in cases:
        r1 = find_median_sorted_arrays(a, b)
        r2 = find_median_merge(a, b)
        status = "OK" if abs(r1 - expected) < 1e-9 and abs(r2 - expected) < 1e-9 else "FAIL"
        print(f"{status} {a}+{b} -> 二分={r1} 归并={r2}")
