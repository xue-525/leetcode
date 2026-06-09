# LeetCode 33 - 搜索旋转排序数组（Search in Rotated Sorted Array）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 33 |
| 难度 | 🟡 Medium |
| 标签 | 数组、二分查找 |

升序数组（**无重复**）在某未知点被**旋转**（如 `[0,1,2,4,5,6,7]` → `[4,5,6,7,0,1,2]`）。给定旋转后的数组和 `target`，返回其下标，不存在返回 -1。要求 $O(\log n)$。

> **核心本质**：一句话——**旋转后数组虽不整体有序，但以中点切开，必有一半是有序的**。每次二分判断"哪一半有序"，再看 target 是否落在那个有序半区间内：在就往那半找，不在就往另一半找。关键是先识别有序半，再用"有序半的边界"精确判断 target 归属。

**示例：**
```
输入：nums = [4,5,6,7,0,1,2], target = 0  -> 4
输入：nums = [4,5,6,7,0,1,2], target = 3  -> -1
```

---

## 二、核心知识点突破

### 1. 旋转数组的结构

旋转把数组分成两段各自升序的部分，中间有一个"断崖"（最大值后面突然跌到最小值）。例如 `[4,5,6,7,0,1,2]` = 升序段 `[4,5,6,7]` + 升序段 `[0,1,2]`。

### 2. 中点必落在某一段，另一半必有序

取中点 `mid`，比较 `nums[lo]` 和 `nums[mid]`：
- 若 `nums[lo] <= nums[mid]`：**左半 `[lo, mid]` 有序**。
- 否则：**右半 `[mid, hi]` 有序**。

总有一半是干净的升序区间——这是判断的支点。

### 3. 判断 target 在不在有序半

确定了有序半后，用它的两个端点判断 target 是否落在其中：
- 左半有序且 `nums[lo] <= target < nums[mid]`：target 在左半，`hi = mid-1`；否则去右半 `lo = mid+1`。
- 右半有序且 `nums[mid] < target <= nums[hi]`：target 在右半，`lo = mid+1`；否则去左半 `hi = mid-1`。

注意端点的 `<=` / `<`，用有序半的**闭端点**判断最稳。

### 4. 为什么一次比较能砍一半

每轮要么命中，要么把搜索区间缩小到"确定包含 target 的那一半"，所以仍是 $O(\log n)$。

---

## 三、简单粗暴解法（次优解 / 线性扫描）

### 思路拆解

最直接：**遍历整个数组**，逐个比较，找到 target 返回下标，没找到返回 -1。完全忽略"旋转有序"结构。

### Python3 代码

```python
from typing import List


def search_linear(nums: List[int], target: int) -> int:
    for i, v in enumerate(nums):
        if v == target:                  # 逐个比对
            return i
    return -1
```

### 瓶颈分析

时间 $O(n)$，没利用数组的（旋转）有序性，不满足题目 $O(\log n)$ 的硬性要求。数据量大时显著慢于二分。它只用于确认题意/对拍。最优解通过"识别有序半 + 判断归属"把每轮砍半，达到对数级。

---

## 四、最优解法思路（一次二分判有序半，Python3）

### 人类思考过程

1. 二分取中点，若命中直接返回。
2. 判断哪半有序（比 `nums[lo]` 与 `nums[mid]`）。
3. 用有序半的端点判断 target 在不在其中，决定往哪半收缩。

### 代码

```python
from typing import List


def search(nums: List[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:            # 左半 [lo, mid] 有序
            if nums[lo] <= target < nums[mid]:   # target 落在左半
                hi = mid - 1
            else:
                lo = mid + 1
        else:                                # 右半 [mid, hi] 有序
            if nums[mid] < target <= nums[hi]:   # target 落在右半
                lo = mid + 1
            else:
                hi = mid - 1
    return -1
```

### 思路小结

`nums[lo] <= nums[mid]` 区分有序半，再用有序半的闭端点 `[nums[lo], nums[mid])` 或 `(nums[mid], nums[hi]]` 精确判断 target 归属，每轮砍掉一半。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(\log n)$ | 每轮搜索区间折半。 |
| **空间** | $O(1)$ | 只用 lo/hi/mid。 |

> **对比线性 $O(n)$**：识别有序半使旋转数组也能二分，满足对数级要求。

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **`nums[lo] <= nums[mid]` 用 `<=` 而非 `<`**：当 `lo == mid`（区间剩两三个元素）时，`<=` 保证把单元素左半判为有序，避免遗漏。
2. **判断 target 归属的区间端点**：左半用 `nums[lo] <= target < nums[mid]`，右半用 `nums[mid] < target <= nums[hi]`，闭/开端点要对应有序半的边界，写错会错判方向。
3. **单元素 / 空数组**：`[]` 返回 -1；`[1]` 命中或 -1。
4. **未旋转的数组**（旋转点为 0）：本算法天然兼容（整段有序时左半判断成立）。
5. **含重复元素**：本题保证无重复；若有重复是 LeetCode 81，`nums[lo]==nums[mid]` 时无法判定有序半，需 `lo += 1` 退化处理。

### 🔍 面试官可能的追问（Follow-up）⭐高频

1. **「数组含重复元素（LeetCode 81）？」**
   → 当 `nums[lo] == nums[mid] == nums[hi]` 时无法判断哪半有序，只能 `lo+=1, hi-=1` 收缩，最坏退化为 $O(n)$。

2. **「先找旋转点再二分？」**
   → 另一种思路：先二分找到最小值下标（旋转点，见 LeetCode 153），把数组逻辑上"复原"，再在对应半段做普通二分。两次二分，思路更分层。

3. **「找旋转数组的最小值（LeetCode 153）？」**
   → 见 `leetcode_153_find_minimum_rotated.md`，是本题的姊妹题。

### 🔗 关联题目

- **LeetCode 153** 寻找旋转排序数组中的最小值（见 `leetcode_153_find_minimum_rotated.md`）
- **LeetCode 81** 搜索旋转排序数组 II（含重复）
- **LeetCode 35** 搜索插入位置（二分基础，见 `leetcode_35_search_insert_position.md`）
