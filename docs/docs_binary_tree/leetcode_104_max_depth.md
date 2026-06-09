# LeetCode 104 - 二叉树的最大深度（Maximum Depth of Binary Tree）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 104 |
| 难度 | 🟢 Easy |
| 标签 | 树、深度优先搜索、广度优先搜索、二叉树 |

返回二叉树的最大深度 = 从根到最远叶子的最长路径上的**节点数**。

> **核心本质**：这是二叉树**递归思维**的入门模板题。一棵树的最大深度 = **它左右子树深度的较大者 + 1**（加的 1 是根自己这一层）。这种"**整棵树的解 = 子树的解 + 当前节点贡献**"的分解，是几乎所有树形递归题的通用框架。一句话——**depth = 1 + max(左深, 右深)**。

**示例：**
```
输入：root = [3, 9, 20, null, null, 15, 7]
输出：3
```

---

## 二、核心知识点突破

### 1. 递归的"自顶向下分解"

求整棵树的深度，可以**委托**给子树：

```
maxDepth(root) = 1 + max(maxDepth(root.left), maxDepth(root.right))
```

- **递归出口**：空节点深度为 0。
- **递归体**：拿到左右子树的深度，取大者 +1。

这就是树形递归的"三步走"：定边界 → 求子问题 → 合并。理解了它，226、543、110 等一大批树题都是同一套路的变形。

### 2. 为什么是 max 而不是 sum？

深度是"**最长**的一条根到叶路径"，所以左右子树取**较深**的那条，用 `max`。如果是求"所有路径节点总数"才用 sum——别混淆。

### 3. 另一视角：BFS 层序遍历

最大深度 = 树的**层数**。用 BFS 一层一层地处理，每处理完一整层 `depth += 1`：

```python
while q:
    depth += 1
    for _ in range(len(q)):      # 关键：先固定当前层节点数
        node = q.popleft()
        加入左右孩子
```

**`for _ in range(len(q))` 这行是层序遍历的精髓**——在循环开始时锁定"当前层"的节点个数，把当前层全部弹出、下一层全部入队，从而严格按层推进。

---

## 三、最优解法思路（Python3）

### 递归 DFS（最简洁）

```python
def max_depth(root: Optional[TreeNode]) -> int:
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
```

### BFS 层序（按层计数）

```python
from collections import deque

def max_depth_bfs(root: Optional[TreeNode]) -> int:
    if root is None:
        return 0
    depth = 0
    q = deque([root])
    while q:
        depth += 1
        for _ in range(len(q)):         # 固定取出当前整层
            node = q.popleft()
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
    return depth
```

---

## 四、复杂度深度剖析

| 解法 | 时间 | 空间 | 说明 |
|------|------|------|------|
| 递归 DFS | $O(n)$ | $O(h)$ | 递归栈深度等于树高 `h`，最坏（斜树）$O(n)$。 |
| BFS 层序 | $O(n)$ | $O(n)$ | 队列最坏存下最宽一层，满二叉树约 $n/2$。 |

> 平衡树时 DFS 空间 $O(\log n)$ 更省；但极度倾斜的树用 DFS 可能栈溢出，此时 BFS 更稳。

---

## 五、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **空树**：返回 0。递归靠 `if root is None`，BFS 靠开头判空。
2. **单节点**：深度 1。
3. **单边斜树**：`[1,2,null,3,null,4]` 深度 4。递归正确，但极深时注意 DFS 栈溢出风险。
4. **深度的定义**：本题数**节点数**（根算 1 层）。有些题问"边数"会少 1，看清定义。

### 🔍 面试官可能的追问（Follow-up）

1. **「求最小深度（LeetCode 111）有何不同？」**
   → 最小深度是根到**最近叶子**的距离，要小心：若一个节点只有一个孩子，不能取 `min(左,右)`（空子树不是叶子路径），需特判只走非空那侧。

2. **「判断是否平衡二叉树（LeetCode 110）？」**
   → 在求深度的同时检查每个节点左右子树高度差是否 ≤ 1，后序遍历一趟搞定。

3. **「DFS 和 BFS 怎么选？」**
   → 求深度两者皆可；DFS 代码短、平衡树省空间，BFS 适合"按层"需求且避免深递归栈溢出。

### 🔗 关联题目

- **LeetCode 111** 二叉树的最小深度（注意单孩子特判）
- **LeetCode 110** 平衡二叉树（求高度 + 判平衡）
- **LeetCode 543** 二叉树的直径（求高度时顺带更新答案，见 `leetcode_543_diameter_of_binary_tree.md`）
- **LeetCode 102** 二叉树的层序遍历（BFS 模板同源）
