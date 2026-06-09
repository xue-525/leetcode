# LeetCode 34 - 在排序数组中查找元素的第一个和最后一个位置（Find First and Last Position）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 34 |
| 难度 | 🟡 Medium |
| 标签 | 数组、二分查找 |

给定升序数组 `nums`（**可能含重复**）和 `target`，返回 target 出现的**第一个**和**最后一个**下标 `[first, last]`；不存在返回 `[-1, -1]`。要求 $O(\log n)$。

> **核心本质**：一句话——**做两次二分：一次找"左边界"（第一个 == target），一次找"右边界"（最后一个 == target）**。难点全在边界处理：找左边界时即使命中也要继续向左收缩，找右边界时命中要继续向右收缩。掌握"lower_bound / upper_bound"两个模板，本题迎刃而解。

**示例：**
```
输入：nums = [5,7,7,8,8,10], target = 8  -> [3, 4]
输入：nums = [5,7,7,8,8,10], target = 6  -> [-1, -1]
```

---

## 二、核心知识点突破

### 1. 两个边界，两次二分

- **左边界**：第一个 `>= target` 的位置（lower_bound）。若该位置元素正好 == target，即为 first；否则 target 不存在。
- **右边界**：可由"第一个 `> target` 的位置（upper_bound）减 1"得到 last。

所以核心是实现两个二分：`lower_bound(x)` = 第一个 ≥ x 的下标，`upper_bound(x)` = 第一个 > x 的下标。

### 2. lower_bound 模板

```python
def lower_bound(nums, x):
    lo, hi = 0, len(nums)        # 左闭右开 [lo, hi)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < x:
            lo = mid + 1
        else:
            hi = mid             # >= x，收缩右界但保留 mid
    return lo
```

### 3. 用 lower_bound 同时求两个边界

- `first = lower_bound(nums, target)`，若 `first == len(nums)` 或 `nums[first] != target`，则不存在，返回 `[-1,-1]`。
- `last = lower_bound(nums, target + 1) - 1`（"第一个 > target 的位置"减 1，即最后一个 == target）。

一个模板复用两次，最优雅。

### 4. 为什么命中不能立即返回

普通二分找到 target 就 return，但本题要边界，命中后还可能左边/右边有更多相同值，必须继续收缩才能定位到最左/最右。

---

## 三、简单粗暴解法（次优解 / 线性扫描两端）

### 思路拆解

最直白：**从左往右扫**找到第一个等于 target 的下标作为 first；**从右往左扫**找到第一个等于 target 的下标作为 last。或者一次遍历记录所有等于 target 的下标取首尾。完全不用二分。

### Python3 代码

```python
from typing import List


def search_range_linear(nums: List[int], target: int) -> List[int]:
    first = last = -1
    for i in range(len(nums)):
        if nums[i] == target:
            if first == -1:
                first = i        # 第一次遇到
            last = i             # 不断更新到最后一次
    return [first, last]
```

### 瓶颈分析

简单到不会错，但**时间 $O(n)$**，没利用有序性。题目明确要求 $O(\log n)$，所以这是不达标的解法——面试官会直接追问"能否做到对数级"。当数组很大且 target 出现很多次时，线性扫描尤其浪费。最优解两次二分各 $O(\log n)$。

---

## 四、最优解法思路（两次二分，Python3）

### 人类思考过程

1. 写一个 `lower_bound(x)` 返回第一个 ≥ x 的下标。
2. `first = lower_bound(target)`，检查它是否真等于 target。
3. `last = lower_bound(target+1) - 1`，即最后一个等于 target 的位置。

### 代码

```python
from typing import List


def search_range(nums: List[int], target: int) -> List[int]:
    def lower_bound(x: int) -> int:
        lo, hi = 0, len(nums)            # 左闭右开
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < x:
                lo = mid + 1             # 偏小，右移
            else:
                hi = mid                 # >= x，保留 mid 收缩右界
        return lo

    first = lower_bound(target)
    # target 不存在：越界或该位置不等于 target
    if first == len(nums) or nums[first] != target:
        return [-1, -1]
    last = lower_bound(target + 1) - 1   # 第一个 > target 的位置减 1
    return [first, last]
```

### 思路小结

一个 `lower_bound` 模板调用两次（`target` 与 `target+1`）就拿到首尾，代码精炼、边界自洽，是本题最干净的写法。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(\log n)$ | 两次二分各 $O(\log n)$。 |
| **空间** | $O(1)$ | 只用常数指针。 |

> **对比线性 $O(n)$**：二分满足题目对数级要求，是考点正解。

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **target 不存在**：`first` 越界或 `nums[first] != target` 时返回 `[-1,-1]`，别忘了这层检查。
2. **空数组**：`lower_bound` 返回 0，0 == len(nums)，判定不存在，返回 `[-1,-1]`。
3. **target 出现一次**：first == last。
4. **整型溢出**：`target + 1` 在 Python 无问题；其他语言注意 `target` 为 INT_MAX 时 +1 溢出，可改用独立的 upper_bound 模板。
5. **开闭区间一致性**：本模板用左闭右开 `[0, len)` + `lo<hi` + `hi=mid`，别和闭区间模板混用。

### 🔍 面试官可能的追问（Follow-up）

1. **「不写两个不同模板，能否只用 lower_bound 求右边界？」**
   → 正是本解法：`last = lower_bound(target+1) - 1`，避免单独写 upper_bound。

2. **「统计 target 出现次数？」**
   → `last - first + 1`（存在时），即两边界之差加一。

3. **「用 Python `bisect` 怎么写？」**
   → `bisect_left(nums,target)` 与 `bisect_right(nums,target)-1` 分别是首尾；面试通常要求手写理解原理。

### 🔗 关联题目

- **LeetCode 35** 搜索插入位置（lower_bound 基础，见 `leetcode_35_search_insert_position.md`）
- **LeetCode 704** 二分查找
- **LeetCode 33** 搜索旋转排序数组（见 `leetcode_33_search_rotated_array.md`）
