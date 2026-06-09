# LeetCode 46 - 全排列（Permutations）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 46 |
| 难度 | 🟡 Medium |
| 标签 | 数组、回溯 |

给定一个**不含重复数字**的数组 `nums`，返回其所有可能的**全排列**（顺序不同算不同排列）。

> **核心本质**：一句话——**这是回溯（Backtracking）的入门模板题**。回溯的精髓是"**做选择 → 递归深入 → 撤销选择**"地暴力枚举一棵决策树。每一层从"还没用过的数字"里挑一个放进当前排列，挑满 `n` 个就得到一个完整排列。关键是用 `used` 标记防止同一个数字被重复使用。

**示例：**
```
输入：nums = [1, 2, 3]
输出：[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
```

---

## 二、核心知识点突破

### 1. 回溯三部曲

回溯本质是带"撤销"的 DFS，三个固定动作：

1. **做选择**：把一个候选加入当前路径 `path`。
2. **递归**：基于这个选择继续往下搜。
3. **撤销选择**：递归返回后，把刚加入的移除（`path.pop()`），恢复现场，以便尝试下一个候选。

撤销是回溯区别于普通 DFS 的灵魂——它让同一个 `path` 列表被复用，遍历完整棵决策树。

### 2. 决策树视角

全排列的决策树：第一层选第 1 个位置放谁（n 种选择），第二层选第 2 个位置放谁（剩 n-1 种）……叶子节点（path 长度 == n）就是一个完整排列。共 `n!` 个叶子。

### 3. `used` 数组防重复选取

因为排列要用到每个数字恰好一次，需要一个 `used` 布尔数组记录"哪些下标已经在当前 path 里"。选择时跳过 `used[i]` 为真的。撤销时把 `used[i]` 改回 False。

### 4. 收集结果要深拷贝

`path` 是被反复修改的同一个列表，加入结果时必须 `path[:]` 或 `list(path)` 做**快照**，否则结果里全是对同一个（最终为空的）列表的引用。

---

## 三、简单粗暴解法（次优解 / 调库 itertools.permutations）

### 思路拆解

Python 标准库 `itertools.permutations` 直接生成全排列。面试中"暴力/偷懒"的写法就是直接调它，几行搞定——适合验证思路或非面试场景。

### Python3 代码

```python
from itertools import permutations
from typing import List


def permute_lib(nums: List[int]) -> List[List[int]]:
    # itertools.permutations 返回元组迭代器，转成列表的列表
    return [list(p) for p in permutations(nums)]
```

### 瓶颈分析

结果本身就是 `n!` 个排列，时间下界注定 $O(n \cdot n!)$，调库并不会更快。它"次优"的点在于：

1. **面试通常禁止直接调库**——考的就是你能否手写回溯框架。
2. **不可定制**：一旦题目变成"有重复元素去重""带剪枝条件"，库函数就无能为力，必须回到手写回溯。

所以它适合快速拿到正确答案对拍，但学习/面试要掌握手写版。

---

## 四、最优解法思路（回溯模板，Python3）

### 人类思考过程

1. 我要逐个位置决定放谁，维护一个当前排列 `path` 和一个"谁用过了"的 `used`。
2. 当 `path` 凑满 `n` 个，记录一份快照。
3. 否则遍历所有数字，挑一个没用过的：标记、加入、递归、然后撤销标记和移除——尝试下一个。

### 代码

```python
from typing import List


def permute(nums: List[int]) -> List[List[int]]:
    n = len(nums)
    res: List[List[int]] = []
    path: List[int] = []
    used = [False] * n

    def backtrack():
        if len(path) == n:           # 凑满一个完整排列
            res.append(path[:])      # ★ 深拷贝快照
            return
        for i in range(n):
            if used[i]:              # 该数字已在 path 中，跳过
                continue
            used[i] = True           # 做选择
            path.append(nums[i])
            backtrack()              # 递归深入
            path.pop()               # 撤销选择
            used[i] = False

    backtrack()
    return res
```

### 思路小结

`backtrack` 在决策树上深度优先地走，`used`+`path` 共同维护"当前已选"，撤销操作保证遍历所有分支。这套"选择-递归-撤销"骨架可套用到几乎所有排列/组合/子集问题。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(n \times n!)$ | 共 $n!$ 个排列，每个长度 n，复制快照 $O(n)$。这是输出规模本身决定的下界。 |
| **空间** | $O(n)$ | 递归栈深 n、`path`、`used` 各 $O(n)$。结果数组 $O(n \cdot n!)$ 不计入额外空间。 |

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **忘记深拷贝**：`res.append(path)` 而非 `path[:]`，结果会全是空列表（引用同一对象）。这是回溯头号 bug。
2. **忘记撤销**：漏掉 `path.pop()` 或 `used[i]=False`，会污染后续分支。
3. **空数组**：`nums=[]` 时返回 `[[]]`（一个空排列），注意不是 `[]`。
4. **单元素**：`[1]` → `[[1]]`。

### 🔍 面试官可能的追问（Follow-up）⭐高频

1. **「如果数组含重复元素（LeetCode 47 全排列 II）？」**
   → 先排序，回溯时加去重剪枝：`if i>0 and nums[i]==nums[i-1] and not used[i-1]: continue`，跳过"同值且前一个相同值还没用"的分支，避免生成重复排列。

2. **「不用 `used` 数组，能否原地交换实现？」**
   → 可以：用"固定前缀 + 交换剩余"的写法，`swap(nums[start], nums[i])` 递归后再换回，省 `used` 数组。

3. **「组合（LeetCode 77）/ 子集（78）与排列回溯模板的区别？」**
   → 组合/子集用 `start` 控制"只往后选"避免顺序重复；排列用 `used` 因为顺序敏感、可回头选前面的。

### 🔗 关联题目

- **LeetCode 78** 子集（见 `leetcode_78_subsets.md`）
- **LeetCode 47** 全排列 II（去重）
- **LeetCode 39** 组合总和（见 `leetcode_39_combination_sum.md`）
- **LeetCode 77** 组合
