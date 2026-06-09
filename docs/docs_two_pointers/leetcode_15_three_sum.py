"""
LeetCode 15 - 三数之和（3Sum）

给你一个整数数组 nums，判断是否存在三元组 [nums[i], nums[j], nums[k]]
满足 i != j、i != k、j != k，同时 nums[i] + nums[j] + nums[k] == 0。
请返回所有和为 0 且不重复的三元组。

注意：答案中不可以包含重复的三元组。
"""

from typing import List


# ---------------------------------------------------------------------------
# 最优解：排序 + 固定一个数 + 对撞双指针
# 时间复杂度 O(n^2)，空间复杂度 O(log n)（排序栈空间，忽略结果数组）
# ---------------------------------------------------------------------------
def three_sum(nums: List[int]) -> List[List[int]]:
    nums.sort()                          # 排序是双指针与去重的前提
    n = len(nums)
    res = []

    for i in range(n - 2):
        # 剪枝1：排序后若最小的数都 > 0，三数之和不可能为 0，直接结束
        if nums[i] > 0:
            break
        # 去重1：固定数 nums[i] 与前一个相同，会产生重复三元组，跳过
        if i > 0 and nums[i] == nums[i - 1]:
            continue

        left, right = i + 1, n - 1       # 在 i 右侧区间内对撞
        while left < right:
            s = nums[i] + nums[left] + nums[right]
            if s < 0:
                left += 1                # 和偏小，左指针右移增大
            elif s > 0:
                right -= 1               # 和偏大，右指针左移减小
            else:
                res.append([nums[i], nums[left], nums[right]])
                # 去重2：跳过与当前 left / right 相同的值，避免重复三元组
                while left < right and nums[left] == nums[left + 1]:
                    left += 1
                while left < right and nums[right] == nums[right - 1]:
                    right -= 1
                left += 1                # 收缩到下一对不同的数
                right -= 1

    return res


if __name__ == "__main__":
    cases = [
        ([-1, 0, 1, 2, -1, -4], [[-1, -1, 2], [-1, 0, 1]]),
        ([0, 1, 1], []),                 # 无解
        ([0, 0, 0], [[0, 0, 0]]),        # 全 0，仅一组
        ([0, 0, 0, 0], [[0, 0, 0]]),     # 重复元素去重
    ]
    for nums, expected in cases:
        got = three_sum(nums)
        status = "OK" if got == expected else "FAIL"
        print(f"{status} {nums} -> {got}")
