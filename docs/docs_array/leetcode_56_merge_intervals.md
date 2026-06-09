# LeetCode 56 - 合并区间（Merge Intervals）

## 题目描述

以数组 `intervals` 表示若干个区间的集合，其中单个区间为 `intervals[i] = [start_i, end_i]`。
请合并所有重叠的区间，并返回一个不重叠的区间数组，该数组需恰好覆盖输入中的所有区间。

**示例 1：**
```
输入：intervals = [[1,3],[2,6],[8,10],[15,18]]
输出：[[1,6],[8,10],[15,18]]
解释：[1,3] 和 [2,6] 重叠，合并为 [1,6]
```

**示例 2：**
```
输入：intervals = [[1,4],[4,5]]
输出：[[1,5]]
解释：[1,4] 和 [4,5] 共享端点 4，视为重叠，合并为 [1,5]
```

---

## 何时两个区间重叠？

```
区间 A = [a_start, a_end]
区间 B = [b_start, b_end]

若 A 在 B 之前（a_start <= b_start），则重叠条件为：
    b_start <= a_end

即 B 的起点 早于或等于 A 的终点
```

直观图示：

```
重叠情况一（部分重叠）：   [----A----]
                                [----B----]

重叠情况二（包含）：        [-------A-------]
                                 [---B---]

重叠情况三（刚好相接）：   [----A----]
                                       [----B----]   ← b_start == a_end，也算重叠

不重叠：                   [---A---]
                                          [---B---]
```

---

## 方法：排序 + 贪心遍历（最优解）

### 核心知识点

**为什么先排序？**

未排序时，相邻的区间不一定有关联，需要两两比较（O(n²)）。
排序后，只有**相邻区间**才可能重叠，只需线性扫描一遍（O(n)），整体 O(n log n)。

**排序依据：** 按区间的起点 `start` 从小到大排序。排序后，对于任意 `i < j`，有 `intervals[i][0] <= intervals[j][0]`，即后面的区间起点一定不早于前面的区间起点。

### 思路

```
1. 按 start 排序
2. 用 result 列表存放已合并的区间，先放入第一个区间
3. 从第二个区间开始遍历：
   - 取出 result 中最后一个区间 last
   - 若当前区间的 start <= last 的 end：重叠，更新 last 的 end = max(last_end, cur_end)
   - 否则：不重叠，直接将当前区间加入 result
4. 返回 result
```

### 代码

```python
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        # Step 1：按区间起点排序
        intervals.sort(key=lambda x: x[0])

        result = [intervals[0]]     # 先放入第一个区间

        for i in range(1, len(intervals)):
            cur_start, cur_end = intervals[i]
            last_start, last_end = result[-1]

            if cur_start <= last_end:
                # 有重叠：更新 result 最后一个区间的终点
                result[-1][1] = max(last_end, cur_end)
            else:
                # 无重叠：直接追加
                result.append(intervals[i])

        return result


# 测试
intervals1 = [[1,3],[2,6],[8,10],[15,18]]
intervals2 = [[1,4],[4,5]]
intervals3 = [[1,4],[0,4]]      # 包含乱序情况
intervals4 = [[1,4],[0,0]]      # 完全不重叠

solution = Solution()
print(solution.merge(intervals1))   # [[1,6],[8,10],[15,18]]
print(solution.merge(intervals2))   # [[1,5]]
print(solution.merge(intervals3))   # [[0,4]]
print(solution.merge(intervals4))   # [[0,0],[1,4]]
```

---

## 执行过程逐步示意

以 `intervals = [[1,3],[2,6],[8,10],[15,18]]` 为例：

**排序后（已经有序，不变）：**
```
[[1,3], [2,6], [8,10], [15,18]]
```

**遍历过程：**

```
初始：result = [[1,3]]

Step 1：cur=[2,6], last=[1,3]
  → cur_start(2) <= last_end(3)，重叠
  → 更新 end = max(3,6) = 6
  → result = [[1,6]]

Step 2：cur=[8,10], last=[1,6]
  → cur_start(8) > last_end(6)，不重叠
  → 追加 [8,10]
  → result = [[1,6],[8,10]]

Step 3：cur=[15,18], last=[8,10]
  → cur_start(15) > last_end(10)，不重叠
  → 追加 [15,18]
  → result = [[1,6],[8,10],[15,18]]

最终结果：[[1,6],[8,10],[15,18]]
```

---

再以包含关系为例：`intervals = [[1,10],[2,5],[6,9]]`

```
排序后：[[1,10],[2,5],[6,9]]

初始：result = [[1,10]]

Step 1：cur=[2,5], last=[1,10]
  → cur_start(2) <= last_end(10)，重叠
  → 更新 end = max(10,5) = 10   ← 注意：被包含时 end 不变
  → result = [[1,10]]

Step 2：cur=[6,9], last=[1,10]
  → cur_start(6) <= last_end(10)，重叠
  → 更新 end = max(10,9) = 10
  → result = [[1,10]]

最终结果：[[1,10]]   ← 后两个区间完全被第一个包含
```

---

## 复杂度分析

| 项目 | 结果 |
|------|------|
| 时间复杂度 | O(n log n)，排序主导，遍历为 O(n) |
| 空间复杂度 | O(n)，result 最多存 n 个区间 |

---

## 容易出错的细节

### 细节 1：合并时取 max，而非直接赋值

```python
# 错误写法（忽略了被包含的情况）
result[-1][1] = cur_end

# 正确写法
result[-1][1] = max(last_end, cur_end)
```

**原因：** 若当前区间被前一个区间完全包含（如 `[1,10]` 和 `[2,5]`），`cur_end < last_end`，直接赋值会把终点缩小，破坏已合并的区间。

### 细节 2：端点相等也算重叠

```python
if cur_start <= last_end:   # 用 <=，不是 <
```

`[1,4]` 和 `[4,5]` 共享端点 4，合并为 `[1,5]`。

### 细节 3：排序后仍需处理乱序输入

```python
intervals.sort(key=lambda x: x[0])   # 必须先排序
```

输入 `[[2,6],[1,3]]` 未排序时，直接遍历会得到错误结果。

---

## 知识点总结

### 1. 区间问题通用套路

```
遇到区间类问题，第一步几乎永远是：按 start 排序
排序后，将 O(n²) 的两两比较降为 O(n) 的线性扫描
```

### 2. 贪心策略

本题贪心体现在：
- 每次只看当前区间与**已合并区间的最后一个**是否重叠
- 因为已经排序，更早的区间不可能与后续区间重叠（其 end 已被记录）
- 局部最优（每步正确合并）→ 全局最优（所有区间正确合并）

### 3. `result[-1]` 技巧

用列表的最后一个元素代表"当前正在构建的区间"，每次判断新区间是否能并入它：

```python
result[-1][1] = max(result[-1][1], cur_end)   # 原地更新，无需弹出再插入
```

### 4. 相关题目

| 题目 | 变化点 |
|------|--------|
| LeetCode 56（本题） | 合并所有重叠区间 |
| LeetCode 57 | 在已合并的区间列表中插入一个新区间 |
| LeetCode 986 | 两个区间列表的交集 |
| LeetCode 452 | 用最少数量的箭刺穿气球（本质是求不重叠区间数） |
| LeetCode 435 | 无重叠区间（最多保留多少不重叠区间） |

---

## 完整代码（含注释版）

```python
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        # 按区间起点升序排列，保证只需比较相邻区间
        intervals.sort(key=lambda x: x[0])

        result = [intervals[0]]

        for i in range(1, len(intervals)):
            cur_start, cur_end = intervals[i]
            last_end = result[-1][1]

            if cur_start <= last_end:
                # 重叠：扩展当前区间的右端点
                # 用 max 处理完全包含的情况（cur_end 可能小于 last_end）
                result[-1][1] = max(last_end, cur_end)
            else:
                # 不重叠：开启新区间
                result.append([cur_start, cur_end])

        return result
```
