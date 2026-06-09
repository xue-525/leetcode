# LeetCode 39 - 组合总和（Combination Sum）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 39 |
| 难度 | 🟡 Medium |
| 标签 | 数组、回溯 |

给定**无重复**正整数数组 `candidates` 和目标 `target`，找出所有使数字和为 `target` 的组合。**同一个数字可以无限次重复选用**。组合不能重复（顺序无关）。

> **核心本质**：一句话——**回溯枚举组合，靠"`start` 起点不回头"去重 + "允许重复选同一元素"实现无限取用**。与子集/排列的区别只在一处：因为可以重复用一个数字，递归时**下一层仍从当前下标 `i` 开始**（而不是 `i+1`）。再用"和超过 target 就剪枝"避免无效深入。

**示例：**
```
输入：candidates = [2, 3, 6, 7], target = 7
输出：[[2,2,3], [7]]
```

---

## 二、核心知识点突破

### 1. 组合去重：`start` 不回头

`[2,2,3]` 和 `[2,3,2]` 是同一个组合。为避免重复，规定**只能按下标从前往后选**：递归时传一个 `start`，循环 `for i in range(start, n)`，下一层从 `i`（可重复）或 `i+1`（不可重复）开始。本题可重复 → 传 `i`。

### 2. 允许重复 → 下一层从 `i` 开始

普通组合（不可重复）下一层传 `i+1`；本题同一数字可无限用，所以**传 `i`**——意味着"还能继续选 nums[i]"。这一字之差是本题与组合总和 II（40 题，不可重复）的核心区别。

### 3. 剪枝：和超过 target 就停

维护剩余目标 `remain = target - 已选和`。一旦某候选 `nums[i] > remain`，加它必超标，可跳过。**若先把 candidates 排序**，则一旦 `nums[i] > remain` 可直接 `break`（后面的更大，全不可行），剪枝更狠。

### 4. 终止条件

- `remain == 0`：找到一个合法组合，记录快照。
- `remain < 0`：超标，回退（排序+break 后基本不会进入）。

---

## 三、简单粗暴解法（次优解 / 无剪枝回溯）

### 思路拆解

最朴素的回溯：不排序、不提前剪枝，只在 `remain == 0` 时收集、`remain < 0` 时返回。每层从 `start` 遍历到末尾，选了就把 `remain` 减去该值，递归（下一层仍从 `i`）。能跑出正确答案，但会深入很多注定超标的分支才发现 `remain < 0`。

### Python3 代码

```python
from typing import List


def combination_sum_naive(candidates: List[int], target: int) -> List[List[int]]:
    res: List[List[int]] = []
    path: List[int] = []

    def backtrack(start: int, remain: int):
        if remain == 0:                  # 命中目标
            res.append(path[:])
            return
        if remain < 0:                   # 超标才回退（晚了一步）
            return
        for i in range(start, len(candidates)):
            path.append(candidates[i])
            backtrack(i, remain - candidates[i])   # 下一层仍从 i（可重复）
            path.pop()

    backtrack(0, target)
    return res
```

### 瓶颈分析

逻辑正确，但**剪枝太晚**：它要等到 `remain < 0`（已经多选了一个超标元素）才回退，意味着探索了大量无效的更深分支。当 candidates 含较小数字、target 较大时，决策树会膨胀得很厉害，常数明显偏大。最优解通过**排序 + `nums[i] > remain` 时 break**，在进入分支之前就砍掉，效率显著提升。

---

## 四、最优解法思路（排序 + 剪枝回溯，Python3）

### 人类思考过程

1. 先把 candidates 排序，便于剪枝。
2. 回溯：`remain == 0` 记录答案。
3. 遍历候选时，若 `candidates[i] > remain`，因已排序，后面只会更大，直接 `break`。
4. 否则选它，递归下一层仍从 `i`（允许重复），再撤销。

### 代码

```python
from typing import List


def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    candidates.sort()                    # 排序以支持 break 剪枝
    res: List[List[int]] = []
    path: List[int] = []

    def backtrack(start: int, remain: int):
        if remain == 0:                  # 找到一个组合
            res.append(path[:])
            return
        for i in range(start, len(candidates)):
            if candidates[i] > remain:   # ★ 已排序，后面更大，直接停
                break
            path.append(candidates[i])   # 选择
            backtrack(i, remain - candidates[i])  # 仍从 i：可重复选
            path.pop()                   # 撤销

    backtrack(0, target)
    return res
```

### 思路小结

排序让"超标即 break"成立，把无效分支挡在递归之外；`start` 保证组合不重复；下一层传 `i` 实现元素可重复使用。三点共同构成本题最优解。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(N^{T/m})$ 量级 | 难有精确闭式；N=候选数，T=target，m=最小候选值。决策树深度最多 $T/m$，每层分支 N，剪枝后实际远小于此上界。 |
| **空间** | $O(T/m)$ | 递归栈与 path 深度最多 $T/m$（全选最小元素时）。不计结果数组。 |

> **对比无剪枝版**：排序+break 不改变最坏上界，但极大减少实际探索的分支数，是工程上的关键优化。

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **下一层传 `i` 还是 `i+1`**：本题可重复传 `i`；写成 `i+1` 会漏掉 `[2,2,3]` 这类重复使用的组合。
2. **去重靠 `start`**：不能用全局遍历，否则会出现 `[2,3,2]` 等重复组合。
3. **深拷贝**：`res.append(path[:])`。
4. **target 为 0 / 无解**：返回 `[[]]` 还是 `[]`？本题正整数候选，target≥1，无解返回 `[]`。
5. **候选含大于 target 的数**：排序后 break 自动跳过。

### 🔍 面试官可能的追问（Follow-up）⭐高频

1. **「每个数字只能用一次，且数组含重复（LeetCode 40 组合总和 II）？」**
   → 下一层传 `i+1`（不可重复用同一元素），并加同层去重 `if i>start and candidates[i]==candidates[i-1]: continue`（先排序），避免重复组合。

2. **「限定组合长度为 k（LeetCode 216 组合总和 III）？」**
   → 候选固定为 1-9 各用一次，回溯时额外约束 `len(path)==k` 才在 `remain==0` 时记录。

3. **「只求组合的数目，不要具体组合？」**
   → 转为完全背包 DP：`dp[t] += dp[t-coin]`，$O(N \cdot target)$，比回溯快得多。

### 🔗 关联题目

- **LeetCode 40** 组合总和 II（元素不可重复用 + 去重）
- **LeetCode 216** 组合总和 III（限定个数）
- **LeetCode 322** 零钱兑换（完全背包，见 `docs_dp/leetcode_322_coin_change.md`）
- **LeetCode 78** 子集（组合模板，见 `leetcode_78_subsets.md`）
