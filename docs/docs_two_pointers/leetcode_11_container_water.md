# LeetCode 11 - 盛最多水的容器

## 题目描述

给定一个长度为 n 的整数数组 `height`，有 n 条垂线，第 i 条线的两个端点为 `(i, 0)` 和 `(i, height[i])`。

找出其中的两条线，使得它们与 x 轴共同构成的容器可以容纳最多的水，返回容器可以储存的最大水量。

**示例：**
```
输入：height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
输出：49
解释：选第 2 根柱子(高度8)和第 9 根柱子(高度7)，宽度为 7，面积 = min(8,7) * 7 = 49
```

**核心公式：**
```
面积 = min(height[left], height[right]) * (right - left)
```
容量由**较矮的那根柱子**和**两柱子之间的距离**共同决定。

---

## 方法一：暴力双 for 循环

### 思路

枚举所有可能的柱子对 `(i, j)`，计算每对组合的面积，记录最大值。

```
对于每个 i，遍历它右边所有的 j：
  area = min(height[i], height[j]) * (j - i)
  更新最大值
```

### 代码

```python
class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        max_water = 0

        for i in range(n):
            for j in range(i + 1, n):
                # 容量 = 较矮柱子的高度 × 两柱子间的距离
                area = min(height[i], height[j]) * (j - i)
                max_water = max(max_water, area)

        return max_water


# 测试
height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
solution = Solution()
print(solution.maxArea(height))  # 输出：49
```

### 执行过程示意（部分）

```
i=0, j=1: min(1,8) * 1 = 1
i=0, j=2: min(1,6) * 2 = 2
...
i=1, j=8: min(8,7) * 7 = 49  ← 最大值
...
```

### 复杂度分析

| 项目 | 结果 |
|------|------|
| 时间复杂度 | O(n²)，两层循环，n=9 时约 36 次计算 |
| 空间复杂度 | O(1)，只用了常数个变量 |

**缺点：** 数据量大时（n=10^5），需要 50 亿次计算，会超时（TLE）。

---

## 方法二：双指针法（最优解）

### 核心知识点：双指针

双指针是一种常见的算法技巧，用两个指针从不同位置出发，根据条件向中间移动，将 O(n²) 的枚举降低到 O(n)。

**适用场景：**
- 数组/字符串的区间问题
- 需要枚举两个端点的问题
- 数据有单调性可以利用（移动一端不可能变好时，果断放弃）

### 思路

将两个指针分别放在数组的**最左端**和**最右端**，每次计算当前面积，然后**移动较矮的那根柱子**对应的指针。

**为什么移动较矮的一侧？**

假设 `height[left] < height[right]`：
- 当前面积受限于左侧较矮的柱子
- 如果移动右指针（right 向左），宽度减小，而高度最多还是 `height[left]`，面积只会变小或不变
- 因此右指针没有任何价值，必须移动左指针（left 向右），才有可能遇到更高的柱子，获得更大面积

这是一种**贪心策略**：放弃不可能产生最优解的选项。

### 代码

```python
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1
        max_water = 0

        while left < right:
            # 计算当前面积
            area = min(height[left], height[right]) * (right - left)
            max_water = max(max_water, area)

            # 移动较矮一侧的指针
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_water


# 测试
height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
solution = Solution()
print(solution.maxArea(height))  # 输出：49
```

### 执行过程示意

```
height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
索引：    0  1  2  3  4  5  6  7  8

步骤 1: left=0(h=1), right=8(h=7)  → area=min(1,7)*8=8,   移动 left（1<7）
步骤 2: left=1(h=8), right=8(h=7)  → area=min(8,7)*7=49,  移动 right（8>=7）
步骤 3: left=1(h=8), right=7(h=3)  → area=min(8,3)*6=18,  移动 right（8>=3）
步骤 4: left=1(h=8), right=6(h=8)  → area=min(8,8)*5=40,  移动 right（8>=8）
步骤 5: left=1(h=8), right=5(h=4)  → area=min(8,4)*4=16,  移动 right（8>=4）
步骤 6: left=1(h=8), right=4(h=5)  → area=min(8,5)*3=15,  移动 right（8>=5）
步骤 7: left=1(h=8), right=3(h=2)  → area=min(8,2)*2=4,   移动 right（8>=2）
步骤 8: left=1(h=8), right=2(h=6)  → area=min(8,6)*1=6,   移动 right（8>=6）
步骤 9: left=1, right=1，left < right 不成立，退出循环

最大面积 = 49
```

### 复杂度分析

| 项目 | 结果 |
|------|------|
| 时间复杂度 | O(n)，两个指针各走一遍，最多 n 步 |
| 空间复杂度 | O(1)，只用了常数个变量 |

---

## 两种方法对比

| 对比项 | 暴力双循环 | 双指针 |
|--------|-----------|--------|
| 时间复杂度 | O(n²) | O(n) |
| 空间复杂度 | O(1) | O(1) |
| 代码复杂度 | 简单直观 | 需要理解贪心逻辑 |
| 是否会超时 | n 较大时超时 | 不会 |
| 推荐程度 | 理解思路用 | 面试/提交用 |

---

## 相关知识点总结

### 1. 双指针模式

```
left = 0
right = n - 1
while left < right:
    # 处理 [left, right] 区间
    if 某条件:
        left += 1
    else:
        right -= 1
```

常见题型：
- LeetCode 11：盛最多水的容器
- LeetCode 15：三数之和
- LeetCode 42：接雨水
- LeetCode 167：两数之和 II

### 2. 贪心策略

贪心的核心：每一步都做当前**局部最优**的选择，从而达到**全局最优**。

本题中的贪心：当前较矮一侧的指针，无论另一侧怎么变，它所能形成的最大面积已经被算过了，果断舍弃，移动它。

### 3. 面积计算

```python
area = min(height[left], height[right]) * (right - left)
#          ↑ 高度取两者较小值              ↑ 宽度 = 下标之差
```
