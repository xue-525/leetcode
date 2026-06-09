# LeetCode 226 - 翻转二叉树（Invert Binary Tree）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 226 |
| 难度 | 🟢 Easy |
| 标签 | 树、深度优先搜索、广度优先搜索、二叉树 |

翻转二叉树：把每个节点的左右子树互换，返回根节点。

> **核心本质**：翻转 = 对**每一个节点**交换其左右孩子。用递归思维：先翻转左右子树，再交换二者（或先交换再递归，先序/后序皆可）。这是树递归"对每个节点做同一件事"的最简范例。一句话——**递归地交换每个节点的左右孩子**。（这道题因 Max Howell 面试 Google 被拒的轶事而出名。）

**示例：**
```
输入：root = [4, 2, 7, 1, 3, 6, 9]
输出：       [4, 7, 2, 9, 6, 3, 1]
```

---

## 二、核心知识点突破

### 1. 递归分解

翻转整棵树 = 翻转左子树 + 翻转右子树 + 交换两者。空节点无需翻转，直接返回。

```python
left = invert(root.left)
right = invert(root.right)
root.left, root.right = right, left
```

**先序还是后序无所谓**：可以"先交换 root 的左右、再递归"，也可以"先递归、再交换"，两种顺序结果相同——因为交换操作和子树翻转互不干扰。

### 2. Python 元组交换的便利

```python
root.left, root.right = root.right, root.left
```

右侧先打包成元组再解包，**同时**完成交换，不需要临时变量，也不会出现"先赋值左、导致右丢失"的问题。若用其他语言要 `tmp` 中转。

### 3. BFS 迭代视角

也可以用队列层序遍历，对**每个出队节点**交换其左右孩子，再把孩子入队：

```python
node.left, node.right = node.right, node.left
```

无论 DFS 还是 BFS，本质都是"遍历所有节点，各自交换左右"，遍历方式不影响正确性。

---

## 三、最优解法思路（Python3）

### 递归（推荐）

```python
def invert_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    if root is None:
        return None
    left = invert_tree(root.left)
    right = invert_tree(root.right)
    root.left, root.right = right, left
    return root
```

### BFS 迭代

```python
from collections import deque

def invert_tree_bfs(root: Optional[TreeNode]) -> Optional[TreeNode]:
    if root is None:
        return None
    q = deque([root])
    while q:
        node = q.popleft()
        node.left, node.right = node.right, node.left   # 交换
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
    return root
```

---

## 四、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(n)$ | 每个节点访问一次、交换一次。 |
| **空间** | $O(h)$ | 递归栈深度等于树高；BFS 为队列宽度 $O(n)$ 最坏。 |

---

## 五、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **空树**：返回 `None`。递归与 BFS 开头都要判空。
2. **单节点**：无子树，交换两个 `None`，结果不变。
3. **只有一侧子树**：交换后该子树挪到另一侧，正确。
4. **就地修改 vs 新建**：本题就地交换指针即可，无需复制节点。

### 🔍 面试官可能的追问（Follow-up）

1. **「先序交换和后序交换有区别吗？」**
   → 结果无区别。但若在交换**前**就用到了 `root.left`/`root.right` 做别的判断，则需注意顺序。本题纯交换，先后皆可。

2. **「如何判断两棵树互为镜像？」**
   → 即 **LeetCode 101 对称二叉树**：比较"一棵的左 vs 另一棵的右"，是翻转思想的判定版（见 `leetcode_101_symmetric_tree.md`）。

3. **「迭代用栈（DFS）还是队列（BFS）？」**
   → 都行，把 `deque.popleft()` 换成 `stack.pop()` 即变 DFS，正确性不变。

### 🔗 关联题目

- **LeetCode 101** 对称二叉树（镜像判定，见 `leetcode_101_symmetric_tree.md`）
- **LeetCode 104** 二叉树最大深度（同款树递归模板，见 `leetcode_104_max_depth.md`）
- **LeetCode 114** 二叉树展开为链表（递归改结构）
- **LeetCode 951** 翻转等价二叉树（翻转 + 同构判断）
