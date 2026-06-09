"""
LeetCode 239 - 滑动窗口最大值（Sliding Window Maximum）

给你一个整数数组 nums，有一个大小为 k 的滑动窗口从数组最左侧移动到最右侧。
你只可以看到窗口内的 k 个数字。每次窗口向右移动一位，返回每个窗口里的
最大值，组成结果数组。

示例：nums = [1,3,-1,-3,5,3,6,7], k = 3 -> [3,3,5,5,6,7]
"""

from collections import deque
from typing import List


# ---------------------------------------------------------------------------
# 最优解：单调递减双端队列（存下标）
# 时间复杂度 O(n)，空间复杂度 O(k)
# ---------------------------------------------------------------------------
def max_sliding_window(nums: List[int], k: int) -> List[int]:
    dq = deque()        # 存下标，对应的值从队首到队尾单调递减
    res = []

    for i, x in enumerate(nums):
        # 1. 队尾维护单调性：比当前值小的都不可能再成为最大值，弹出
        while dq and nums[dq[-1]] <= x:
            dq.pop()
        dq.append(i)

        # 2. 队首维护窗口范围：下标滑出窗口左界 [i-k+1, i] 则移除
        if dq[0] <= i - k:
            dq.popleft()

        # 3. 窗口形成后（i 到达 k-1）记录队首即最大值
        if i >= k - 1:
            res.append(nums[dq[0]])

    return res


if __name__ == "__main__":
    cases = [
        ([1, 3, -1, -3, 5, 3, 6, 7], 3, [3, 3, 5, 5, 6, 7]),
        ([1], 1, [1]),
        ([9, 11], 2, [11]),
        ([4, -2], 2, [4]),
        ([1, 3, 1, 2, 0, 5], 3, [3, 3, 2, 5]),
    ]
    for nums, k, expected in cases:
        got = max_sliding_window(nums, k)
        status = "OK" if got == expected else "FAIL"
        print(f"{status} nums={nums} k={k} -> {got}")
