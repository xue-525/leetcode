# LeetCode 42 - 接雨水（Trapping Rain Water）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 42 |
| 难度 | 🔴 Hard |
| 标签 | 数组、双指针、动态规划、单调栈 |

给定 `n` 个非负整数表示宽度为 1 的柱子高度图 `height`，计算下雨后能接多少雨水。

> **核心本质**：千万别想着"一个坑一个坑地算面积"——那会陷入复杂的区间讨论。本题的题眼是**「逐列计算水位」**：**第 `i` 根柱子上方能积多少水，只取决于它左边最高墙和右边最高墙中的较矮者**，即 `water[i] = min(leftMax, rightMax) - height[i]`。一旦想通这一点，剩下的全是"如何高效求每根柱子的左右最大值"，最优解用**对撞双指针**把它压到 O(n) 时间、O(1) 空间。

**示例：**
```
输入：height = [0,1,0,2,1,0,1,3,2,1,2,1]
输出：6
```

---

## 二、核心知识点突破

### 1. 转换视角：从"算面积"到"算每一列的水位"

整体看一片积水区域很难下手。换成**逐列（逐柱）独立计算**：把每根柱子正上方那一格一格的水加起来即可。问题就分解成 `n` 个互相独立的子问题。

### 2. 木桶原理：水位由两侧较矮的墙决定

第 `i` 根柱子头顶的水，会被左右两边的"墙"挡住。水能积多高，取决于**左边最高墙 `leftMax` 和右边最高墙 `rightMax` 中较矮的那个**（木桶短板效应）。再减去柱子自身高度，就是这一列的存水量：

```
water[i] = min(leftMax[i], rightMax[i]) - height[i]      （若为负则记 0）
```

这就是整道题的**核心公式**，三种解法都围绕它展开。

### 3. 解法演进：DP → 双指针

- **DP 解法（易懂）**：预处理两个数组 `leftMax[]`、`rightMax[]`，再套公式求和。时间 $O(n)$，但要 $O(n)$ 额外空间。
- **双指针解法（最优）**：关键观察——**我们其实不需要同时知道精确的左右最大值，只需要知道哪一边更矮。**

### 4. 双指针为什么成立？（本题最难的一步）

设左右指针 `left`、`right`，各自维护**走过区域**的最大值 `left_max`、`right_max`。

> **断言**：当 `left_max < right_max` 时，左指针处的水位**一定**由 `left_max` 决定，与右边精确的最大值无关。

为什么？因为右边存在一堵 `right_max` 的墙，而 `right_max > left_max`，所以左指针真正的右侧最高墙 `rightMax`（不论具体多高）必然 `≥ right_max > left_max`。于是 `min(leftMax, rightMax) = left_max` 被 `left_max` 锁死，可以**当场结算**这一列的水，然后放心地把矮的那侧指针向内移动。

**一句话**：谁的"已知最高墙"矮，谁那侧的水位就被自己锁定，先算谁、再移谁。

---

## 三、最优解法思路（Python3）

### 人类思考过程 → 代码逻辑

1. 左右指针 `left=0`、`right=n-1` 对撞；`left_max`、`right_max` 初始化为两端高度。
2. 每轮比较 `left_max` 与 `right_max`：
   - `left_max < right_max` → 移动**左**指针，更新 `left_max`，结算 `left_max - height[left]`；
   - 否则 → 移动**右**指针，对称处理。
3. 直到两指针相遇，累计即答案。

### 代码（对撞双指针，最优）

```python
from typing import List


def trap(height: List[int]) -> int:
    if not height:
        return 0

    left, right = 0, len(height) - 1
    left_max, right_max = height[left], height[right]  # 两侧已知的最高墙
    water = 0

    while left < right:
        # 谁的最高墙矮，谁那侧水位就由这堵矮墙唯一决定，可安全结算
        if left_max < right_max:
            left += 1
            left_max = max(left_max, height[left])
            water += left_max - height[left]   # 该列水量 = 左侧水位 - 自身高度
        else:
            right -= 1
            right_max = max(right_max, height[right])
            water += right_max - height[right]

    return water
```

### 对照代码（DP，更直观、空间 O(n)）

```python
def trap_dp(height: List[int]) -> int:
    n = len(height)
    if n == 0:
        return 0
    left_max, right_max = [0] * n, [0] * n
    left_max[0] = height[0]
    for i in range(1, n):
        left_max[i] = max(left_max[i - 1], height[i])
    right_max[n - 1] = height[n - 1]
    for i in range(n - 2, -1, -1):
        right_max[i] = max(right_max[i + 1], height[i])
    return sum(min(left_max[i], right_max[i]) - height[i] for i in range(n))
```

---

## 四、复杂度深度剖析

| 解法 | 时间 | 空间 | 说明 |
|------|------|------|------|
| **对撞双指针** | $O(n)$ | $O(1)$ | 两指针共走 `n` 步，只用常数个变量。**最优解。** |
| DP 预处理 | $O(n)$ | $O(n)$ | 多了 `left_max[]`、`right_max[]` 两个数组。 |
| 暴力（逐列向两侧扫） | $O(n^2)$ | $O(1)$ | 每列都重新扫一遍左右最大值，会超时。 |

> 双指针的精髓在于：用"只需知道哪边更矮"这一洞察，**把 DP 的两个 O(n) 数组优化掉**，空间从 $O(n)$ 降到 $O(1)$。

---

## 五、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **空数组 / 长度 < 3**：`[]`、`[5]`、`[3,4]` 都接不到水，应返回 0。代码开头 `if not height` 兜底，双指针在 `left < right` 不成立时自然返回 0。
2. **单调数组**：`[1,2,3,4]`（递增）、`[4,3,2,1]`（递减）都接不到任何水，结果为 0——可用来自检逻辑。
3. **更新顺序**：必须**先移动指针、再更新 `max`、最后结算水量**。若把 `left_max` 更新写在移动之前，会算进柱子自身导致结果偏大。
4. **比较用 `<` 还是 `<=`**：`left_max == right_max` 时归入哪侧都正确（两边水位一样），但要保证逻辑自洽，别两边都不处理导致死循环。

### 🔍 面试官可能的追问（Follow-up）

1. **「请用单调栈再写一种解法。」**
   → 维护一个**高度递减的单调栈**存下标。当遇到比栈顶高的柱子时，栈顶形成"凹槽底部"，弹出它并以"左边界（新栈顶）、右边界（当前柱）"按层计算横向积水。时间 $O(n)$、空间 $O(n)$，是面试常考的第二解法。

2. **「二维接雨水（LeetCode 407）怎么做？」**
   → 一维的"两侧短板"升级为"四周最低边界"，需用**最小堆**从最外圈向内收缩（类似 Dijkstra），每次取当前边界最矮的格子向内灌水。难度显著上升。

3. **「能否边接收数据流边回答总积水？」**
   → 流式场景下 leftMax 可增量维护，但 rightMax 依赖未来数据，一般需缓存或离线处理。

### 🔗 关联题目

- **LeetCode 11** 盛最多水的容器（同为对撞双指针，但只取两条线、不累加，见 `leetcode_11_container_water.md`）
- **LeetCode 84** 柱状图中最大的矩形（单调栈姊妹题，思路与 Follow-up 1 互通）
- **LeetCode 407** 接雨水 II（二维版，最小堆）
- **LeetCode 238** 除自身以外数组的乘积（同属"预处理左右信息"的前后缀思想）
