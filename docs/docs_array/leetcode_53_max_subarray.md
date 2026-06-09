# LeetCode 53 - 最大子序和（Maximum Subarray）

## 题目描述

给定一个整数数组 `nums`，找到一个具有最大和的**连续子数组**（子数组最少包含一个元素），返回其最大和。

**示例：**
```
输入：nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
输出：6
解释：连续子数组 [4, -1, 2, 1] 的和最大，为 6
```

**注意：**
- 子数组必须是**连续**的，不能跳跃选取元素
- 数组中可能含有负数
- 数组长度至少为 1

---

## 方法一：暴力枚举

### 思路

枚举所有可能的子数组起点 `i` 和终点 `j`，计算每个子数组的和，记录最大值。

```
对于每个起点 i：
    维护一个当前和，从 i 开始不断向右扩展
    每扩展一个元素就更新最大值
```

### 代码

```python
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n = len(nums)
        max_sum = nums[0]   # 至少包含一个元素，初始化为第一个元素

        for i in range(n):
            current_sum = 0
            for j in range(i, n):
                current_sum += nums[j]          # 子数组 [i..j] 的和
                max_sum = max(max_sum, current_sum)

        return max_sum


# 测试
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
solution = Solution()
print(solution.maxSubArray(nums))   # 输出：6
```

### 复杂度分析

| 项目 | 结果 |
|------|------|
| 时间复杂度 | O(n²)，两层循环 |
| 空间复杂度 | O(1) |

**缺点：** n 较大时效率低，面试中不推荐作为最终答案。

---

## 方法二：动态规划（Kadane 算法）——最优解

### 核心知识点：动态规划（Dynamic Programming）

动态规划是将一个复杂问题分解成若干**重叠子问题**，通过保存子问题的结果避免重复计算，从而高效求解。

**动态规划三要素：**

| 要素 | 说明 |
|------|------|
| 状态定义 | `dp[i]` 表示什么？ |
| 状态转移方程 | `dp[i]` 如何由之前的状态推导出来？ |
| 初始值 | 边界条件是什么？ |

### 状态定义

```
dp[i] = 以 nums[i] 结尾的连续子数组的最大和
```

**关键点：** `dp[i]` 要求子数组必须包含 `nums[i]`，即以 `nums[i]` 作为最后一个元素。

### 状态转移方程

对于 `nums[i]`，有两种选择：

1. **加入前面的子数组：** `dp[i] = dp[i-1] + nums[i]`
2. **从当前元素重新开始：** `dp[i] = nums[i]`

取两者较大值：

```
dp[i] = max(dp[i-1] + nums[i], nums[i])
      = max(dp[i-1], 0) + nums[i]
```

**直观理解：**
- 如果前面积累的和 `dp[i-1] > 0`，带上它能让结果更大，继续延伸
- 如果 `dp[i-1] <= 0`，带上它只会拖累当前元素，直接丢掉，从 `nums[i]` 重新开始

### 初始值

```
dp[0] = nums[0]     # 只有一个元素时，最大和就是它本身
```

### 最终答案

```
max(dp[0], dp[1], ..., dp[n-1])   # 所有状态中的最大值
```

因为最大子数组可以在任意位置结束，所以取所有 `dp[i]` 的最大值。

---

### 代码（标准 DP 数组版）

```python
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [0] * n
        dp[0] = nums[0]

        for i in range(1, n):
            dp[i] = max(dp[i-1] + nums[i], nums[i])

        return max(dp)


# 测试
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
solution = Solution()
print(solution.maxSubArray(nums))   # 输出：6
```

### 代码（空间优化版）

由于 `dp[i]` 只依赖 `dp[i-1]`，不需要存整个数组，用一个变量滚动更新即可。

```python
class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_sum = nums[0]       # 全局最大值
        cur_sum = nums[0]       # 以当前元素结尾的最大子数组和

        for i in range(1, len(nums)):
            # 如果前面的和为负，丢弃，从当前元素重新开始
            cur_sum = max(cur_sum + nums[i], nums[i])
            max_sum = max(max_sum, cur_sum)

        return max_sum


# 测试
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
solution = Solution()
print(solution.maxSubArray(nums))   # 输出：6
```

---

### 执行过程逐步示意

```
nums = [-2,  1, -3,  4, -1,  2,  1, -5,  4]
索引：   0   1   2   3   4   5   6   7   8

i=0: cur_sum = -2,          max_sum = -2
i=1: cur_sum = max(-2+1,1)  = max(-1,1)  = 1,   max_sum = 1
i=2: cur_sum = max(1-3,-3)  = max(-2,-3) = -2,  max_sum = 1
i=3: cur_sum = max(-2+4,4)  = max(2,4)   = 4,   max_sum = 4
i=4: cur_sum = max(4-1,-1)  = max(3,-1)  = 3,   max_sum = 4
i=5: cur_sum = max(3+2,2)   = max(5,2)   = 5,   max_sum = 5
i=6: cur_sum = max(5+1,1)   = max(6,1)   = 6,   max_sum = 6   ← 最大值
i=7: cur_sum = max(6-5,-5)  = max(1,-5)  = 1,   max_sum = 6
i=8: cur_sum = max(1+4,4)   = max(5,4)   = 5,   max_sum = 6

最终结果：6，对应子数组 [4, -1, 2, 1]
```

### 复杂度分析

| 项目 | 结果 |
|------|------|
| 时间复杂度 | O(n)，只遍历一次数组 |
| 空间复杂度 | O(1)（优化版），O(n)（DP 数组版） |

---

## 两种方法对比

| 对比项 | 暴力枚举 | 动态规划（Kadane） |
|--------|---------|-----------------|
| 时间复杂度 | O(n²) | O(n) |
| 空间复杂度 | O(1) | O(1) |
| 理解难度 | 低 | 中 |
| 是否会超时 | 可能 | 不会 |
| 推荐程度 | 理解思路 | 面试/提交 |

---

## 知识点总结

### 1. Kadane 算法

Kadane 算法是解决最大子数组问题的经典算法，本质是动态规划的空间优化版本。

**核心决策：**
```
如果之前的子数组和 <= 0，抛弃它，从当前元素重新开始。
如果之前的子数组和 > 0，保留它，继续延伸。
```

### 2. 动态规划解题模板

```python
# Step 1：定义状态
# dp[i] = 以第 i 个元素结尾的 xxx 的最优值

# Step 2：写出转移方程
# dp[i] = f(dp[i-1], dp[i-2], ..., nums[i])

# Step 3：确定初始值
# dp[0] = ...

# Step 4：确定遍历顺序
# 通常从左到右

# Step 5：返回结果
# 通常是 dp[n-1] 或 max(dp)
```

### 3. 常见变体题目

| 题目 | 变化点 |
|------|--------|
| LeetCode 53（本题） | 返回最大子数组的和 |
| LeetCode 152 | 最大子数组积（换成乘法） |
| LeetCode 918 | 环形数组的最大子数组和 |
| LeetCode 1749 | 绝对值最大的子数组和 |

掌握本题的 DP 思路，以上变体题目都可以举一反三。
