# LeetCode 437 - 路径总和 III（Path Sum III）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 437 |
| 难度 | 🟡 Medium |
| 标签 | 树、深度优先搜索、二叉树、前缀和、哈希表 |

给定二叉树和目标值 `targetSum`，求**路径数目**，使得路径上节点值之和等于 `targetSum`。路径**不要求从根开始、也不要求到叶结束**，但必须是**自上而下**（父→子方向）的连续节点。

> **核心本质**：一句话——**这是"和为 K 的子数组（LeetCode 560）"在树上的翻版**。把"从根到当前节点的路径"看成一个数组，求"和为 target 的子段数"就等于"有多少个祖先节点，使得 `当前前缀和 - 祖先前缀和 == target`"。用**前缀和 + 哈希表**，在 DFS 下行时记录"根到当前"各前缀和出现的次数，回溯时撤销。

**示例：**
```
输入：root = [10,5,-3,3,2,null,11,3,-2,null,1], targetSum = 8
输出：3   （路径 5->3、5->2->1、-3->11 三条）
```

---

## 二、核心知识点突破

### 1. 路径的约束：自上而下、连续

路径必须沿父→子方向、节点连续，但起点终点任意。所以对任意一条"根到某节点 v"的链，问题变成：这条链（一维数组）里有多少**连续子段和 == target**——和 560 题完全一致。

### 2. 前缀和把"子段和"变成"两前缀之差"

定义 `prefix` = 从根到当前节点路径上的节点值之和。某条以当前节点 `cur` 结尾、从祖先 `a` 的孩子开始的路径，其和 = `prefix(cur) - prefix(a)`。要它等于 `target`，即需要存在祖先 `a` 使 `prefix(a) == prefix(cur) - target`。

于是用哈希表 `cnt` 记录"从根到当前路径上，每个前缀和值出现了几次"，每到一个节点就查 `cnt[prefix - target]` 累加答案。

### 3. DFS 下行记录、回溯撤销（关键）

哈希表只能包含"当前这条根到 cur 的链"上的前缀和，不能混入别的分支。所以：
- **进入**节点：`prefix += val`，查 `cnt[prefix - target]`，再 `cnt[prefix] += 1`。
- **离开**节点（回溯）：`cnt[prefix] -= 1`，把自己从哈希表撤销。

`cnt[0] = 1` 初始化，表示"空前缀"，对应"路径恰好从根开始"的情况。

---

## 三、简单粗暴解法（次优解 / 双重递归）

### 思路拆解

最直接：**枚举每个节点作为路径起点**，从它出发向下 DFS，累加路径和，每当等于 `target` 就计数 +1（注意不能 break，因为后面可能有负数让和再次等于 target）。外层再用一个遍历枚举所有起点。即"对每个节点都跑一遍'以它为起点的路径求和'"。

### Python3 代码

```python
from typing import Optional


def path_sum_naive(root: Optional["TreeNode"], target: int) -> int:
    if root is None:
        return 0

    def count_from(node, remain) -> int:
        """以 node 为路径上一点，统计从某个固定起点延伸到这里和为 target 的条数。"""
        if node is None:
            return 0
        cnt = 0
        remain -= node.val
        if remain == 0:               # 当前路径和正好命中（不能 return，可能还有负数）
            cnt += 1
        cnt += count_from(node.left, remain)
        cnt += count_from(node.right, remain)
        return cnt

    # 以每个节点为起点各算一次，再加上左右子树里的起点
    return (count_from(root, target)
            + path_sum_naive(root.left, target)
            + path_sum_naive(root.right, target))
```

### 瓶颈分析

外层遍历每个节点 $O(n)$，对每个起点又向下 DFS $O(n)$（最坏），整体 **$O(n^2)$**（平衡树 $O(n\log n)$）。对节点很多、很深的树会偏慢。它的优点是**思路极清晰、不易写错**，先用它确保理解题意；最优解用前缀和把重复的"路径求和"合并，降到 $O(n)$。

---

## 四、最优解法思路（前缀和 + 哈希表，Python3）

### 人类思考过程

1. "根到当前节点"是一条链，求"连续子段和 == target 的条数" = 560 题。
2. 用 `prefix` 累计根到当前的和，哈希表 `cnt` 记录各前缀和出现次数。
3. 到当前节点查 `cnt[prefix - target]`，累加答案；下行前登记自己，回溯时撤销。

### 代码

```python
from collections import defaultdict
from typing import Optional


def path_sum(root: Optional["TreeNode"], target: int) -> int:
    cnt = defaultdict(int)
    cnt[0] = 1                       # 空前缀：对应"路径从根开始"
    ans = 0

    def dfs(node, prefix):
        nonlocal ans
        if node is None:
            return
        prefix += node.val           # 根到当前节点的前缀和
        ans += cnt[prefix - target]  # 有多少祖先前缀和 == prefix - target
        cnt[prefix] += 1             # 登记当前前缀和
        dfs(node.left, prefix)
        dfs(node.right, prefix)
        cnt[prefix] -= 1             # ★ 回溯：离开本节点，撤销登记

    dfs(root, 0)
    return ans
```

### 思路小结

`ans += cnt[prefix - target]` 一行把"统计满足条件的祖先"压缩成 $O(1)$ 哈希查询。回溯撤销保证哈希表只反映当前这条根到 cur 的链。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(n)$ | 每个节点访问一次，哈希查询/更新 $O(1)$。 |
| **空间** | $O(n)$ | 哈希表最多存一条根到叶路径上的前缀和 $O(h)$ + 递归栈 $O(h)$，最坏 $O(n)$。 |

> **对比暴力 $O(n^2)$**：前缀和复用了"已走过路径"的信息，避免对每个起点重新求和。

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **节点值可能为负**：路径和命中后**不能停**，因为后续负数+正数可能再次命中。暴力解里不要 `return`。
2. **`cnt[0] = 1` 必不可少**：否则"从根开始正好等于 target"的路径会漏算。
3. **忘记回溯撤销 `cnt[prefix] -= 1`**：会把兄弟分支的前缀和混入，导致多算。
4. **整型范围**：`targetSum` 与节点值可能较大/为负，Python 无溢出问题，但 Java/C++ 要用 long。
5. **空树**：返回 0。

### 🔍 面试官可能的追问（Follow-up）

1. **「这和 560 题（和为 K 的子数组）什么关系？」**
   → 几乎一模一样，只是把"线性数组的前缀和"换成"树上根到节点的前缀和"，DFS 多了回溯撤销这一步。

2. **「如果路径可以任意方向（经过节点拐弯）？」**
   → 那是 LeetCode 124 最大路径和那类的拐点思路，约束完全不同，不能用前缀和直接套。

3. **「要求输出所有具体路径而非数目（Path Sum II / 113）？」**
   → 用回溯记录路径列表，命中时深拷贝加入结果。

### 🔗 关联题目

- **LeetCode 560** 和为 K 的子数组（一维原型，见 `docs_substring/leetcode_560_subarray_sum_equals_k.md`）
- **LeetCode 112** 路径总和（是否存在根到叶路径）
- **LeetCode 113** 路径总和 II（输出所有根到叶路径）
- **LeetCode 124** 二叉树最大路径和（拐点路径，见 `leetcode_124_max_path_sum.md`）
