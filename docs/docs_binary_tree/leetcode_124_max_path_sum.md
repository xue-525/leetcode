# LeetCode 124 - 二叉树中的最大路径和（Binary Tree Maximum Path Sum）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 124 |
| 难度 | 🔴 Hard |
| 标签 | 树、深度优先搜索、动态规划、二叉树 |

路径 = 树中任意一条由相邻节点（父子相连）组成的序列，**至少一个节点**，**不必经过根**。求所有路径中**节点值之和的最大值**。

> **核心本质**：一句话——**这是 [[leetcode_543_diameter_of_binary_tree.md]] 直径题的加权版**。任意一条路径必在某个节点处"拐弯"（左边上来 + 右边下去）。对每个节点，**经过它且拐弯的最大路径和 = 节点值 + 左子树最大贡献 + 右子树最大贡献**（贡献为负就丢弃，取 0）。用后序 DFS：递归返回"从当前节点向下延伸的最大单边路径和"，同时用全局变量更新"拐弯路径和"。

**示例：**
```
输入：root = [-10, 9, 20, null, null, 15, 7]
输出：42      （路径 15 -> 20 -> 7 = 42，不经过根 -10）
```

---

## 二、核心知识点突破

### 1. 路径必在某节点"拐弯"

任何一条路径都有一个**最高点**（深度最小的节点），在那里"从左子树上来、往右子树下去"。枚举每个节点当这个拐点，取最大值即可——和直径题（543）一模一样的拐点思想。

### 2. 两个不同的量（本题灵魂，最易混）

对节点 `node`，定义 `gain(node)` = **从 node 出发、向下走一条单边链**能获得的最大和（要么只走左、要么只走右，因为一条要继续向上贡献给父节点的链不能分叉）：

```
gain(node) = node.val + max(gain(left), gain(right), 0)
```

而**经过 node 拐弯的完整路径和**（答案候选，不再向上贡献）：

```
through(node) = node.val + max(gain(left), 0) + max(gain(right), 0)
```

- `gain` 是**返回值**，给父节点用，只能取左右**之一**（单边）。
- `through` 是**全局更新值**，可同时用左右两边（拐弯），是答案候选。

### 3. 负贡献截断为 0

如果某子树的 `gain` 是负数，带上它只会让总和更小，所以用 `max(gain(child), 0)`——**宁可不要这条子链**。这是处理负数节点的关键。

### 4. 与 543 的对应

543 求"左高 + 右高"（边数），124 求"左 gain + 右 gain + 当前值"（带权且可截断）。框架完全相同：**后序 DFS，返回单边量，全局更新拐弯量**。

---

## 三、简单粗暴解法（次优解 / 枚举拐点 + 重复求单边）

### 思路拆解

不优化地直接照定义：写一个辅助函数 `max_single(node)` 求"从 node 向下的最大单边路径和"。然后**对每个节点**，把它当拐点，算 `node.val + max(max_single(left),0) + max(max_single(right),0)`，取全局最大。问题是 `max_single` 每次都从头递归，没有复用。

### Python3 代码

```python
from typing import Optional


def max_path_sum_naive(root: Optional["TreeNode"]) -> int:
    best = float('-inf')

    def max_single(node):
        """从 node 向下的最大单边路径和（负则截断为 0）。"""
        if node is None:
            return 0
        left = max(max_single(node.left), 0)
        right = max(max_single(node.right), 0)
        return node.val + max(left, right)

    def visit(node):
        nonlocal best
        if node is None:
            return
        left = max(max_single(node.left), 0)    # ★ 每个节点都重新算单边
        right = max(max_single(node.right), 0)
        best = max(best, node.val + left + right)  # 以 node 为拐点
        visit(node.left)
        visit(node.right)

    visit(root)
    return best
```

### 瓶颈分析

`visit` 遍历每个节点 $O(n)$，而每次又调用 `max_single` 从该节点向下 $O(n)$，重复计算严重，整体 **$O(n^2)$**（斜树退化）。最优解的洞察是：**`max_single` 求每个节点单边和的过程本来就遍历了整棵子树**，何不在同一次后序遍历里顺手更新全局拐点最大值？这样把两件事合并成一趟 $O(n)$。

---

## 四、最优解法思路（后序 DFS，一趟搞定，Python3）

### 人类思考过程

1. 我需要"经过某节点拐弯的最大路径和"作答案 → 拐点思想。
2. 求拐点路径需要左右子树各自的"最大向下单边和" → 用递归返回这个值。
3. **关键**：递归求单边和时，顺手用 `当前值 + 左 + 右` 更新全局答案，一趟完成。

### 代码

```python
from typing import Optional


def max_path_sum(root: Optional["TreeNode"]) -> int:
    best = float('-inf')

    def gain(node):
        nonlocal best
        if node is None:
            return 0
        left = max(gain(node.left), 0)    # 左子树贡献，负则丢弃
        right = max(gain(node.right), 0)  # 右子树贡献，负则丢弃
        best = max(best, node.val + left + right)  # 以 node 拐弯的路径和
        return node.val + max(left, right)          # 向上只能给单边
    
    gain(root)
    return best
```

### 思路小结

`gain` 的**返回值**（单边）供父节点继续累加，**副作用**（更新 `best`）记录拐弯答案。两者公式差别：返回 `+ max(left,right)`，更新 `+ left + right`。一趟后序 $O(n)$。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(n)$ | 每个节点被 `gain` 访问一次。 |
| **空间** | $O(h)$ | 递归栈深度等于树高；斜树 $O(n)$，平衡 $O(\log n)$。 |

> **对比暴力 $O(n^2)$**：把"求单边"和"更新拐点"合并到一次后序遍历，是降到 $O(n)$ 的关键，与 543 题同源。

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **全是负数**：如 `[-3]` 答案是 `-3`，`[-2,-1]` 答案是 `-1`。`best` 必须初始化为 `-inf` 而非 0，否则会错误返回 0。注意：拐点更新用 `node.val + left + right`，其中 left/right 已截断为 ≥0，但 `node.val` 本身可负，保证至少包含一个节点。
2. **返回值 vs 全局值混淆**：返回 `node.val + max(left,right)`（单边），更新 `node.val + left + right`（双边）。写反是头号错误。
3. **负贡献未截断**：忘记 `max(gain(child), 0)` 会把拖后腿的子树强行算进去。
4. **单节点**：返回该节点值（可能为负）。
5. **空树**：题目保证至少一个节点，一般无需处理空树；若需，返回 0 或抛错按约定。

### 🔍 面试官可能的追问（Follow-up）

1. **「和 543 直径题什么关系？」**
   → 543 是本题"所有节点值为 1、求边数"的特例。框架完全一致：后序 DFS + 拐点全局更新。

2. **「要求输出具体路径而非和？」**
   → 在更新 `best` 时记录拐点及左右延伸方向，再回溯还原路径节点序列。

3. **「路径必须从根开始？」**
   → 退化为简单的"根向下最大单边和"，直接返回 `gain(root)` 类似量，不需要拐点全局更新。

### 🔗 关联题目

- **LeetCode 543** 二叉树直径（本题的无权特例，见 `leetcode_543_diameter_of_binary_tree.md`）
- **LeetCode 687** 最长同值路径（拐点 + 值约束）
- **LeetCode 104** 最大深度（求 gain 的基础，见 `leetcode_104_max_depth.md`）
