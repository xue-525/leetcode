# LeetCode 236 - 二叉树的最近公共祖先（Lowest Common Ancestor of a Binary Tree）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 236 |
| 难度 | 🟡 Medium |
| 标签 | 树、深度优先搜索、二叉树 |

给定二叉树及两个节点 `p`、`q`（保证都存在于树中），返回它们的**最近公共祖先（LCA）**——即同时是 `p` 和 `q` 祖先、且深度最大的那个节点（节点可以是自己的祖先）。

> **核心本质**：一句话——**对每个节点问"我的左右子树里各自能找到 p 或 q 吗？"**。若 `p`、`q` **分别**位于某节点的左右两侧，该节点就是 LCA；若都在一侧，则 LCA 在那一侧更深处。用一次**后序 DFS**，让每个节点向上"汇报"它的子树里是否包含 p/q，第一个"左右都汇报到"的节点即答案。

**示例：**
```
输入：root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 1
输出：3      （5 在左、1 在右，分叉点是根 3）
输入：p = 5, q = 4
输出：5      （4 在 5 的子树里，5 是自己的祖先）
```

---

## 二、核心知识点突破

### 1. LCA 的两种情形

对候选祖先 `node`：
- **情形 A（分叉）**：`p` 在 `node` 一侧、`q` 在另一侧 → `node` 就是 LCA。
- **情形 B（同侧）**：`p`、`q` 都在 `node` 的某一棵子树里 → LCA 在那棵子树里，更深。
- **特例**：`node` 本身就是 `p`（或 `q`），且另一个在它子树里 → `node` 是 LCA（节点是自己的祖先）。

### 2. 后序 DFS 的"自底向上汇报"

定义递归 `dfs(node)`：在以 `node` 为根的子树中，若找到了 `p` 或 `q`（或它们的 LCA），就返回那个节点；否则返回 `None`。

```python
def dfs(node):
    if node is None or node is p or node is q:
        return node            # 命中 p/q，或到底，原样上报
    left = dfs(node.left)      # 左子树的汇报
    right = dfs(node.right)    # 右子树的汇报
    if left and right:         # 左右各找到一个 -> 当前节点是分叉点 = LCA
        return node
    return left or right       # 只有一侧有，把那一侧的结果继续上报
```

### 3. 为什么 `left and right` 就是答案

`left` 非空意味着"左子树里有 p 或 q"，`right` 非空意味着"右子树里有另一个"。两者分居左右，当前 `node` 正是最深的分叉点。这个判断在递归回溯（后序位置）做，保证从底往上第一个满足的就是最近的。

---

## 三、简单粗暴解法（次优解 / 求两条根到节点路径再比对）

### 思路拆解

最容易想到的"不动脑"做法：分别求出**从根到 `p`** 和**从根到 `q`** 的两条路径（节点列表），然后从头开始逐个比较，**最后一个相同的节点**就是 LCA（两条路径在 LCA 处分岔）。

### Python3 代码

```python
from typing import List, Optional


def lca_naive(root, p, q):
    def find_path(node, target, path) -> bool:
        if node is None:
            return False
        path.append(node)              # 先把自己加入路径
        if node is target:
            return True
        if find_path(node.left, target, path) or \
           find_path(node.right, target, path):
            return True
        path.pop()                     # 回溯：当前节点不在路径上
        return False

    path_p: List = []
    path_q: List = []
    find_path(root, p, path_p)
    find_path(root, q, path_q)

    lca = None
    for a, b in zip(path_p, path_q):   # 逐层比对，最后一个相同即 LCA
        if a is b:
            lca = a
        else:
            break
    return lca
```

### 瓶颈分析

正确且很直观，但**走了两趟 DFS 求路径，还额外存了两条路径列表**（各 $O(h)$ 空间）。时间虽仍是 $O(n)$，但常数更大、空间更多，逻辑也更繁琐。最优解只需**一趟后序 DFS**、不存路径，更简洁优雅。不过路径法有个优点：如果要**同时回答多对 (p,q)** 或输出"分叉点之前的公共路径"，它更灵活。

---

## 四、最优解法思路（一趟后序 DFS，Python3）

### 人类思考过程

1. 我想找"p 和 q 第一次分到左右两边"的那个节点。
2. 让每个节点向上汇报"我子树里有没有 p/q"。
3. 谁第一次发现"左边有一个、右边有一个"，谁就是 LCA。

### 代码

```python
from typing import Optional


def lowest_common_ancestor(root: "TreeNode", p: "TreeNode", q: "TreeNode") -> "TreeNode":
    def dfs(node):
        if node is None or node is p or node is q:
            return node                # 命中目标或到底，上报
        left = dfs(node.left)
        right = dfs(node.right)
        if left and right:             # p、q 分居左右 -> 当前是 LCA
            return node
        return left or right           # 否则把有结果的一侧继续上报

    return dfs(root)
```

### 思路小结

后序遍历保证处理 `node` 时左右子树都已汇报。`left and right` 命中即分叉点；否则非空的那一侧（可能是 p/q 之一，也可能是更深的 LCA）继续向上传。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(n)$ | 每个节点访问一次。 |
| **空间** | $O(h)$ | 递归栈深度等于树高；最坏（斜树）$O(n)$，平衡 $O(\log n)$。 |

> **对比路径法**：路径法同为 $O(n)$ 时间，但要两趟 DFS + 两条路径列表，常数和空间都更大。

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **p 或 q 是另一个的祖先**：如 `q` 在 `p` 子树中，则 LCA 是 `p`。本解法天然正确：dfs 在 `p` 处返回 `p`，另一侧返回 `None`，`left or right` 上报 `p`。
2. **根就是 LCA**：p、q 分居根的左右两侧，正常返回根。
3. **题目保证 p、q 都存在**：若不保证存在，需额外标志判断是否真的两个都找到了。
4. **比较用 `is`（身份）还是 `==`（值）**：本题节点值唯一，用谁都行；但严格应按节点身份 `is`，防止值重复时误判。

### 🔍 面试官可能的追问（Follow-up）⭐高频

1. **「如果是 BST（LeetCode 235）？」**
   → 利用有序性：从根开始，若 p、q 都比当前小走左，都比当前大走右，否则当前就是分叉点 = LCA。$O(h)$ 且无需后序，更快。

2. **「如果节点有指向父节点的指针？」**
   → 转化为"两条链表求交点"（LeetCode 160）：从 p、q 各自向上收集祖先，找首个公共节点。

3. **「需要频繁查询多对 (p,q)？」**
   → 预处理：欧拉序 + ST 表（RMQ）做到 $O(1)$ 查询，或 Tarjan 离线 LCA。

### 🔗 关联题目

- **LeetCode 235** BST 的最近公共祖先（利用有序性更快）
- **LeetCode 160** 相交链表（带父指针时的转化，见 `docs_linked_list/leetcode_160_intersection_linked_list.md`）
- **LeetCode 1644/1650** LCA 变体
