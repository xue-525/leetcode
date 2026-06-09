"""
LeetCode 42 - 接雨水（Trapping Rain Water）

给定 n 个非负整数表示每个宽度为 1 的柱子的高度图，计算按此排列的柱子，
下雨之后能接多少雨水。

示例：height = [0,1,0,2,1,0,1,3,2,1,2,1]，能接 6 个单位的雨水。
"""

from typing import List


# ---------------------------------------------------------------------------
# 最优解：对撞双指针
# 时间复杂度 O(n)，空间复杂度 O(1)
# ---------------------------------------------------------------------------
def trap(height: List[int]) -> int:
    if not height:
        return 0

    left, right = 0, len(height) - 1
    left_max, right_max = height[left], height[right]  # 两侧已知的最高墙
    water = 0

    while left < right:
        # 谁的最高墙矮，谁那一侧的水位就由这堵矮墙唯一决定，可以安全结算
        if left_max < right_max:
            left += 1
            left_max = max(left_max, height[left])
            water += left_max - height[left]   # 当前柱子能接的水 = 左侧水位 - 自身高度
        else:
            right -= 1
            right_max = max(right_max, height[right])
            water += right_max - height[right]

    return water


# ---------------------------------------------------------------------------
# 对照解：动态规划（预处理左右最大值），更直观，空间 O(n)
# 时间复杂度 O(n)，空间复杂度 O(n)
# ---------------------------------------------------------------------------
def trap_dp(height: List[int]) -> int:
    n = len(height)
    if n == 0:
        return 0

    left_max = [0] * n
    right_max = [0] * n
    left_max[0] = height[0]
    for i in range(1, n):
        left_max[i] = max(left_max[i - 1], height[i])
    right_max[n - 1] = height[n - 1]
    for i in range(n - 2, -1, -1):
        right_max[i] = max(right_max[i + 1], height[i])

    # 每根柱子上方的水位 = min(左侧最高, 右侧最高) - 自身高度
    return sum(min(left_max[i], right_max[i]) - height[i] for i in range(n))


if __name__ == "__main__":
    cases = [
        ([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6),
        ([4, 2, 0, 3, 2, 5], 9),
        ([], 0),
        ([1, 2, 3, 4], 0),      # 单调递增，接不到水
        ([4, 3, 2, 1], 0),      # 单调递减，接不到水
    ]
    for height, expected in cases:
        r1 = trap(height)
        r2 = trap_dp(height)
        status = "OK" if r1 == r2 == expected else "FAIL"
        print(f"{status} {height} -> 双指针={r1} DP={r2}")
