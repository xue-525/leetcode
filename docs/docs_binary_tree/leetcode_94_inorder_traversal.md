# LeetCode 94 - 二叉树的中序遍历（Binary Tree Inorder Traversal）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 94 |
| 难度 | 🟢 Easy |
| 标签 | 栈、树、深度优先搜索、二叉树 |

返回二叉树的**中序遍历**结果（**左 → 根 → 右**）。进阶：用迭代实现。

> **核心本质**：中序遍历是二叉树最基础的遍历方式之一，定义就是"**先左子树、再根、后右子树**"。递归写法三行即可；进阶的迭代写法用**显式栈**模拟递归——一路向左压栈，弹出即访问，再转向右子树。一句话——**左根右；递归靠系统栈，迭代靠手动栈**。中序遍历 BST 会得到**升序序列**，这是它最重要的性质。

**示例：**
```
输入：root = 1 → (右)2 → (左)3       输出：[1, 3, 2]
```

---

## 二、核心知识点突破

### 1. 三种 DFS 遍历的区别

二叉树深度优先遍历按"根"的访问时机分三种：

| 遍历 | 顺序 | 根的位置 |
|------|------|----------|
| 前序 Preorder | 根 → 左 → 右 | 最先 |
| **中序 Inorder** | **左 → 根 → 右** | 中间 |
| 后序 Postorder | 左 → 右 → 根 | 最后 |

它们的递归代码骨架完全一样，只是 `res.append(node.val)` 这行**放的位置**不同。

### 2. 递归写法：把定义直接翻译成代码

```python
dfs(node.left)        # 左
res.append(node.val)  # 根
dfs(node.right)       # 右
```

递归利用**系统调用栈**自动保存"回到父节点"的现场，简洁直观。

### 3. 迭代写法：用显式栈模拟

迭代要手动维护一个栈，模拟递归的"压栈—回溯"过程：

```python
while curr or stack:
    while curr:              # ① 一路向左，沿途压栈
        stack.append(curr)
        curr = curr.left
    curr = stack.pop()       # ② 栈顶是当前最左未访问节点
    res.append(curr.val)     # ③ 访问它（根）
    curr = curr.right        # ④ 转向右子树，重复
```

**逻辑**：先尽可能往左走到底（中序最先访问最左），栈顶弹出即"当前最小未访问"，访问后转向其右子树。`while curr or stack` 保证左、根、右都处理完才结束。

### 4. 关键性质：中序遍历 BST = 升序

二叉搜索树（BST）满足"左 < 根 < 右"，所以中序遍历恰好按从小到大输出。许多 BST 题（如 LeetCode 98 验证 BST、230 第 K 小）都基于这个性质。

---

## 三、最优解法思路（Python3）

### 递归

```python
def inorder_recursive(root: Optional[TreeNode]) -> List[int]:
    res = []

    def dfs(node):
        if node is None:
            return
        dfs(node.left)          # 左
        res.append(node.val)    # 根
        dfs(node.right)         # 右

    dfs(root)
    return res
```

### 迭代（进阶）

```python
def inorder_iterative(root: Optional[TreeNode]) -> List[int]:
    res, stack = [], []
    curr = root
    while curr or stack:
        while curr:                 # 一路向左压栈
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()          # 弹出最左节点
        res.append(curr.val)        # 访问根
        curr = curr.right           # 转向右子树
    return res
```

---

## 四、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(n)$ | 每个节点恰好被访问一次。 |
| **空间** | $O(h)$ | `h` 为树高。递归是系统栈深度、迭代是显式栈深度。最坏（退化成链）$O(n)$，平衡树 $O(\log n)$。 |

> 进阶还有 **Morris 遍历**：利用叶子的空指针建立"线索"，做到 $O(1)$ 空间（见 Follow-up）。

---

## 五、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **空树**：返回 `[]`。递归靠 `if node is None` 出口，迭代靠 `while` 条件。
2. **单边斜树**：如只有左孩子的链，迭代的内层 `while curr` 会一路压到底，正确。
3. **迭代的双重条件**：`while curr or stack` 缺一不可——`curr` 管"还有右子树待探"，`stack` 管"还有祖先待访问"。
4. **访问时机**：中序必须在"左子树处理完、右子树处理前"访问根，位置写错就变成前序/后序。

### 🔍 面试官可能的追问（Follow-up）

1. **「前序、后序的迭代怎么写？」**
   → 前序：访问根后先压右孩子再压左孩子。后序：可用"前序(根右左) + 反转"，或双栈法。

2. **「能做到 O(1) 空间吗？」**
   → **Morris 遍历**：遍历时把当前节点的中序前驱的右指针临时指向自己（线索），访问后再恢复，空间 $O(1)$。

3. **「验证一棵树是不是 BST？」**
   → 中序遍历若严格递增则是 BST（LeetCode 98），可边中序边比较前一个值。

### 🔗 关联题目

- **LeetCode 98** 验证二叉搜索树（中序递增性质）
- **LeetCode 230** 二叉搜索树中第 K 小的元素（中序第 k 个）
- **LeetCode 144 / 145** 前序 / 后序遍历（同款递归 + 迭代）
- **LeetCode 102** 二叉树的层序遍历（BFS 遍历，见 `leetcode_104_max_depth.md` 思路）
