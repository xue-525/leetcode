"""
LeetCode 41 - 缺失的第一个正数（First Missing Positive）

给你一个未排序的整数数组 nums，请你找出其中没有出现的最小的正整数。
要求：时间复杂度 O(n)，且只能使用常数级别 O(1) 的额外空间。

示例：nums = [3,4,-1,1] -> 2
"""

from typing import List


# ---------------------------------------------------------------------------
# 最优解：原地哈希（把数组本身当哈希表，让 nums[i] 归位到下标 nums[i]-1）
# 时间复杂度 O(n)，空间复杂度 O(1)
# ---------------------------------------------------------------------------
def first_missing_positive(nums: List[int]) -> int:
    n = len(nums)

    # 目标：让值 v(1<=v<=n) 落到下标 v-1 的位置，即 nums[i] == i+1
    for i in range(n):
        # 当 nums[i] 是 [1, n] 内的正数，且尚未归位时，反复交换到正确位置
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            target = nums[i] - 1
            nums[i], nums[target] = nums[target], nums[i]

    # 找第一个"下标与值不匹配"的位置，缺失的正数就是 i+1
    for i in range(n):
        if nums[i] != i + 1:
            return i + 1

    # 1..n 全部就位，缺失的是 n+1
    return n + 1


if __name__ == "__main__":
    cases = [
        ([1, 2, 0], 3),
        ([3, 4, -1, 1], 2),
        ([7, 8, 9, 11, 12], 1),     # 全部超出范围，缺 1
        ([1, 1], 2),                # 重复元素
        ([], 1),
        ([2, 2, 2, 2], 1),
    ]
    for nums, expected in cases:
        arr = nums[:]
        got = first_missing_positive(arr)
        status = "OK" if got == expected else "FAIL"
        print(f"{status} {nums} -> {got}")
