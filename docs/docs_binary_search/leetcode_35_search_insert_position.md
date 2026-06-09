# LeetCode 35 - 搜索插入位置（Search Insert Position）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 35 |
| 难度 | 🟢 Easy |
| 标签 | 数组、二分查找 |

给定一个**升序**且**无重复**的数组 `nums` 和目标 `target`，若存在返回其下标；若不存在，返回它**按序插入后应在的下标**。要求 $O(\log n)$。

> **核心本质**：一句话——**这是二分查找的"模板基石"**，求的是"**第一个 ≥ target 的位置**"（即 lower_bound）。无论 target 在不在数组里，这个位置都正好是答案：存在时是它的下标，不存在时是它该插入的位置。掌握本题的边界处理，就掌握了所有二分变体的根。

**示例：**
```
输入：nums = [1, 3, 5, 6], target = 5  -> 2
输入：nums = [1, 3, 5, 6], target = 2  -> 1   （插在下标 1）
输入：nums = [1, 3, 5, 6], target = 7  -> 4   （插在末尾）
```

---

## 二、核心知识点突破

### 1. 问题转化为 lower_bound

"插入位置" = "第一个 ≥ target 的下标"。把数组想成一条分界线：左边全 `< target`、右边全 `≥ target`，我们要找的就是这条分界线的位置。这是二分的"查找左边界"模型。

### 2. 闭区间二分模板 `[lo, hi]`

```python
lo, hi = 0, len(nums) - 1
while lo <= hi:
    mid = (lo + hi) // 2
    if nums[mid] < target:
        lo = mid + 1        # mid 太小，答案在右
    else:
        hi = mid - 1        # nums[mid] >= target，答案在 mid 或更左
return lo                    # 循环结束 lo 即第一个 >= target 的位置
```

循环结束时 `lo` 恰好停在第一个 `≥ target` 的位置——这就是答案。

### 3. 为什么返回 `lo`

当 `nums[mid] < target` 时 `lo = mid+1`；当 `nums[mid] >= target` 时 `hi = mid-1`。退出时 `lo > hi`，且 `lo` 左侧全 `< target`、`lo` 及右侧全 `≥ target`，所以 `lo` 就是插入点。即使 target 比所有元素都大，`lo` 会停在 `len(nums)`（末尾插入）。

### 4. mid 防溢出

Python 整数无溢出，`(lo+hi)//2` 即可；其他语言写 `lo + (hi-lo)//2` 防溢出。

---

## 三、简单粗暴解法（次优解 / 线性扫描）

### 思路拆解

最朴素：**从左到右遍历**，找到第一个 `≥ target` 的元素，返回其下标；如果走到末尾都没找到（target 最大），返回 `len(nums)`。完全不用二分，照定义扫一遍。

### Python3 代码

```python
from typing import List


def search_insert_linear(nums: List[int], target: int) -> int:
    for i in range(len(nums)):
        if nums[i] >= target:        # 第一个 >= target 的位置即答案
            return i
    return len(nums)                 # 都比 target 小，插在末尾
```

### 瓶颈分析

逻辑简单到几乎不可能写错，但**时间是 $O(n)$**，没有利用数组"已排序"这个关键条件。题目明确要求 $O(\log n)$，所以线性扫描虽然能 AC（数据小时），却不符合考点——面试官出这道题就是要看二分。当 n 很大（百万级）时，$O(n)$ 与 $O(\log n)$ 差距悬殊。最优解用二分把每次比较都砍掉一半搜索空间。

---

## 四、最优解法思路（二分查找，Python3）

### 人类思考过程

1. 数组有序 → 用二分。
2. 我要找"第一个 ≥ target 的位置"。
3. 比较中点：中点 `< target` 说明答案在右半，`lo = mid+1`；否则答案在中点或左半，`hi = mid-1`。
4. 收敛后 `lo` 即答案。

### 代码

```python
from typing import List


def search_insert(nums: List[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:       # 中点偏小，丢弃左半（含 mid）
            lo = mid + 1
        else:                        # nums[mid] >= target，答案在 mid 或左侧
            hi = mid - 1
    return lo                        # 第一个 >= target 的位置
```

### 思路小结

闭区间 `[lo, hi]` + `lo<=hi` 循环 + 返回 `lo`，是"找左边界"的标准模板。每轮搜索空间减半，$O(\log n)$。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(\log n)$ | 每轮把搜索区间折半。 |
| **空间** | $O(1)$ | 只用 lo/hi/mid 三个指针。 |

> **对比线性 $O(n)$**：二分利用有序性，是本题的考点与正解。

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **target 比所有元素都大**：返回 `len(nums)`（末尾插入），二分的 `lo` 自然停在那里。
2. **target 比所有元素都小**：返回 0。
3. **空数组**：返回 0。
4. **循环条件与返回值配套**：用 `lo<=hi`（闭区间）就返回 `lo`；若用 `lo<hi`（左闭右开 `hi=len(nums)`）则返回 `lo`，但区间更新写法不同，别混用导致差一。
5. **mid 取整方向**：`(lo+hi)//2` 向下取整，配合本模板正确收敛。

### 🔍 面试官可能的追问（Follow-up）

1. **「数组含重复元素，要找 target 第一次/最后一次出现的位置？」**
   → 这就是 LeetCode 34，分别用"找左边界"和"找右边界"两次二分（见 `leetcode_34_search_range.md`）。

2. **「用 Python 的 `bisect` 模块怎么写？」**
   → `bisect.bisect_left(nums, target)` 直接返回插入位置，正是本题答案。面试可提及但通常要求手写。

3. **「如何用左闭右开区间 `[lo, hi)` 实现？」**
   → `hi = len(nums)`，`while lo < hi`，`nums[mid] < target` 时 `lo=mid+1` 否则 `hi=mid`，返回 `lo`。两套模板都要会，关键是自洽。

### 🔗 关联题目

- **LeetCode 34** 在排序数组中查找元素的首末位置（见 `leetcode_34_search_range.md`）
- **LeetCode 704** 二分查找（找精确值）
- **LeetCode 33** 搜索旋转排序数组（见 `leetcode_33_search_rotated_array.md`）
