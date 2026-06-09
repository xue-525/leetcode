# LeetCode 101 - 对称二叉树（Symmetric Tree）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 101 |
| 难度 | 🟢 Easy |
| 标签 | 树、深度优先搜索、广度优先搜索、二叉树 |

判断二叉树是否**轴对称**（沿根的中轴镜像对称）。

> **核心本质**：对称 ≠ 比较单棵树自己，而是**比较两棵子树是否互为镜像**。把问题转化为：根的左子树和右子树是不是镜像？镜像的递归定义是——两节点值相等，且 **`左.左` 镜像 `右.右`**（外侧）、**`左.右` 镜像 `右.左`**（内侧）。一句话——**双指针递归，外侧配外侧、内侧配内侧**。它是 [[leetcode_226_invert_binary_tree]] 翻转思想的"判定版"。

**示例：**
```
[1,2,2,3,4,4,3] → True       [1,2,2,null,3,null,3] → False
```

---

## 二、核心知识点突破

### 1. 关键转化：对称 = 左右子树互为镜像

单看一棵树很难定义"对称"。转换成**两棵树**的关系就清晰了：`root` 对称 ⟺ `root.left` 与 `root.right` **互为镜像**。于是写一个辅助函数 `is_mirror(a, b)` 同时在两棵子树上"对称地"往下走。

### 2. 镜像的递归定义（本题灵魂）

两棵树 `a`、`b` 互为镜像，当且仅当：

```
a.val == b.val
且 a.left  与 b.right 互为镜像   （外侧对外侧）
且 a.right 与 b.left  互为镜像   （内侧对内侧）
```

注意**交叉比较**：`a` 的左要和 `b` 的右比，`a` 的右要和 `b` 的左比。这正是"镜像"——照镜子时你的左手对着镜中人的右手。写成 `a.left vs b.left` 就变成了"判断两树相同"（LeetCode 100），是另一道题。

### 3. 递归出口（空节点处理）

```python
if a is None and b is None: return True    # 都空 -> 对称
if a is None or b is None:  return False   # 一空一非空 -> 不对称
```

顺序很重要：先判"都空"（对称），再判"恰一个空"（不对称），最后才比较值和递归。

### 4. 迭代版：队列成对入队

用队列每次取出**一对**节点比较，并把它们的孩子**按镜像配对**入队：

```python
q.append((a.left, b.right))     # 外侧
q.append((a.right, b.left))     # 内侧
```

同样靠"交叉配对"实现镜像比较。

---

## 三、最优解法思路（Python3）

### 递归

```python
def is_symmetric(root: Optional[TreeNode]) -> bool:
    def is_mirror(a, b):
        if a is None and b is None:
            return True
        if a is None or b is None:
            return False
        return (a.val == b.val
                and is_mirror(a.left, b.right)   # 外侧
                and is_mirror(a.right, b.left))  # 内侧

    return root is None or is_mirror(root.left, root.right)
```

### 迭代（队列）

```python
from collections import deque

def is_symmetric_bfs(root):
    if root is None:
        return True
    q = deque([(root.left, root.right)])
    while q:
        a, b = q.popleft()
        if a is None and b is None:
            continue
        if a is None or b is None or a.val != b.val:
            return False
        q.append((a.left, b.right))     # 外侧配对
        q.append((a.right, b.left))     # 内侧配对
    return True
```

---

## 四、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(n)$ | 每个节点最多被比较一次。 |
| **空间** | $O(h)$ | 递归栈深度等于树高；迭代队列最坏 $O(n)$。 |

---

## 五、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **空树**：视为对称，返回 `True`。
2. **只比较值不比较结构**：`[1,2,2,null,3,null,3]` 值都对得上但结构不镜像，应为 `False`。空节点的配对判断正是为此——一空一非空立即 `False`。
3. **配对方向写错**：必须 `a.left vs b.right`、`a.right vs b.left`（交叉）。写成同侧比较就成了"判断两树相等"，逻辑跑偏。
4. **出口顺序**：先判都空、再判一个空，顺序反了会漏判。

### 🔍 面试官可能的追问（Follow-up）

1. **「判断两棵树是否完全相同（LeetCode 100）？」**
   → 把交叉配对改成同侧：`same(a.left, b.left)` 且 `same(a.right, b.right)`。

2. **「和翻转二叉树（226）什么关系？」**
   → 对称等价于"左子树 == 翻转后的右子树"。可先翻转右子树再与左子树比较，但直接镜像递归更优雅。

3. **「迭代用栈可以吗？」**
   → 可以，把队列换成栈即变 DFS 配对比较，结果不变。

### 🔗 关联题目

- **LeetCode 100** 相同的树（同侧比较版）
- **LeetCode 226** 翻转二叉树（镜像的构造版，见 `leetcode_226_invert_binary_tree.md`）
- **LeetCode 104** 二叉树最大深度（树递归基础，见 `leetcode_104_max_depth.md`）
- **LeetCode 951** 翻转等价二叉树（更复杂的镜像/同构）
