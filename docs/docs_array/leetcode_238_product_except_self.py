"""
LeetCode 238 - 除自身以外数组的乘积（Product of Array Except Self）

给你一个整数数组 nums，返回数组 answer，其中 answer[i] 等于 nums 中除
nums[i] 之外其余各元素的乘积。

要求：不能使用除法，且时间复杂度 O(n)。

示例：nums = [1,2,3,4] -> [24,12,8,6]
"""

from typing import List


# ---------------------------------------------------------------------------
# 最优解：前缀积 × 后缀积（用输出数组 + 一个变量做到 O(1) 额外空间）
# 时间复杂度 O(n)，空间复杂度 O(1)（输出数组不计入）
# ---------------------------------------------------------------------------
def product_except_self(nums: List[int]) -> List[int]:
    n = len(nums)
    answer = [1] * n

    # 第一趟：answer[i] 先存 nums[i] 左侧所有元素的乘积（前缀积）
    prefix = 1
    for i in range(n):
        answer[i] = prefix
        prefix *= nums[i]

    # 第二趟：从右往左乘上 nums[i] 右侧所有元素的乘积（后缀积）
    suffix = 1
    for i in range(n - 1, -1, -1):
        answer[i] *= suffix
        suffix *= nums[i]

    return answer


if __name__ == "__main__":
    cases = [
        ([1, 2, 3, 4], [24, 12, 8, 6]),
        ([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0]),   # 含 0
        ([2, 3], [3, 2]),
        ([0, 0], [0, 0]),                        # 两个 0
        ([5], [1]),                              # 单元素，除自身后空积为 1
    ]
    for nums, expected in cases:
        got = product_except_self(nums)
        status = "OK" if got == expected else "FAIL"
        print(f"{status} {nums} -> {got}")
