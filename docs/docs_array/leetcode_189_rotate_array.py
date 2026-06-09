"""
LeetCode 189 - 轮转数组（Rotate Array）

给定一个整数数组 nums，将数组中的元素向右轮转 k 个位置，其中 k 是非负整数。
要求：原地（in-place）修改，使用 O(1) 额外空间。

示例：nums = [1,2,3,4,5,6,7], k = 3 -> [5,6,7,1,2,3,4]
"""

from typing import List


# ---------------------------------------------------------------------------
# 最优解：三次反转（原地，O(1) 空间）
# 整体反转 -> 反转前 k 个 -> 反转后 n-k 个
# 时间复杂度 O(n)，空间复杂度 O(1)
# ---------------------------------------------------------------------------
def rotate(nums: List[int], k: int) -> None:
    n = len(nums)
    k %= n                       # k 可能大于 n，取模避免无效绕圈

    def reverse(i: int, j: int) -> None:
        while i < j:
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1

    reverse(0, n - 1)            # 1. 整体反转
    reverse(0, k - 1)            # 2. 反转前 k 个（原来的尾部）
    reverse(k, n - 1)            # 3. 反转后 n-k 个（原来的头部）


if __name__ == "__main__":
    cases = [
        ([1, 2, 3, 4, 5, 6, 7], 3, [5, 6, 7, 1, 2, 3, 4]),
        ([-1, -100, 3, 99], 2, [3, 99, -1, -100]),
        ([1, 2], 3, [2, 1]),        # k > n，取模后 k=1
        ([1], 0, [1]),
        ([1, 2, 3], 3, [1, 2, 3]),  # k == n，等于不动
    ]
    for nums, k, expected in cases:
        arr = nums[:]
        rotate(arr, k)
        status = "OK" if arr == expected else "FAIL"
        print(f"{status} {nums} k={k} -> {arr}")
