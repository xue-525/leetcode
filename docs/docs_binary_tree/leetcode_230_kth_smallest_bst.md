# LeetCode 230 - 二叉搜索树中第 K 小的元素（Kth Smallest Element in a BST）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 230 |
| 难度 | 🟡 Medium |
| 标签 | 树、深度优先搜索、二叉搜索树、二叉树 |

给定 BST 根节点 `root` 和整数 `k`，返回树中**第 `k` 小**的元素值（`k` 从 1 计数）。

> **核心本质**：一句话——**BST 的中序遍历就是升序序列，第 k 小 = 中序遍历的第 k 个节点**。所以题目本质是"中序遍历到第 k 个就停"。最优做法是用**迭代中序（显式栈）**，弹出第 k 个时立即返回，无需遍历完整棵树。

**示例：**
```
输入：root = [3, 1, 4, null, 2], k = 1
输出：1
```

---

## 二、核心知识点突破

### 1. BST + 中序 = 升序

这是 BST 最重要的性质：**中序遍历（左→根→右）的访问顺序天然从小到大**。于是"第 k 小"就是中序序列里下标 `k-1` 的值。

### 2. 提前终止是关键优化

如果只是 `inorder` 全存数组取 `arr[k-1]`，要遍历整棵树。但我们只关心前 k 个，**数到第 k 个就可以停**。迭代中序天然支持"边走边数、到点就返回"。

### 3. 迭代中序模板（显式栈）

```python
stack = []
cur = root
while stack or cur:
    while cur:            # 一路向左压栈
        stack.append(cur)
        cur = cur.left
    cur = stack.pop()     # 弹出 = 中序访问
    # 处理 cur.val
    cur = cur.right       # 转向右子树
```

把"处理 `cur.val`"换成"计数，第 k 个就 return"即可。

---

## 三、简单粗暴解法（次优解 / 中序全存数组）

### 思路拆解

最直接：完整中序遍历，把所有值按升序收进列表 `vals`，最后返回 `vals[k-1]`。完全不用动脑，先拿到有序数组再说。

### Python3 代码

```python
from typing import List, Optional


def kth_smallest_naive(root: Optional["TreeNode"], k: int) -> int:
    vals: List[int] = []

    def inorder(node):
        if node is None:
            return
        inorder(node.left)
        vals.append(node.val)      # 中序入列，天然升序
        inorder(node.right)

    inorder(root)
    return vals[k - 1]             # 第 k 小 = 下标 k-1
```

### 瓶颈分析

1. **总是遍历整棵树**，即使 `k=1`（最小值在最左下角）也要把全树走完，浪费。
2. **额外 $O(n)$ 空间**存所有值，而我们只要第 k 个。
   最优解通过"数到 k 即停"把平均开销降到 $O(h+k)$，并省去整段数组。

---

## 四、最优解法思路（迭代中序 + 提前终止，Python3）

### 人类思考过程

1. 第 k 小 = 中序第 k 个 → 我沿中序顺序"数数"。
2. 用栈模拟中序：一路向左压栈到底，弹出即"当前最小未访问"，每弹一个 `k -= 1`。
3. 当 `k == 0`，刚弹出的就是答案，**立即返回**，后面的节点根本不碰。

### 代码

```python
from typing import Optional


def kth_smallest(root: Optional["TreeNode"], k: int) -> int:
    stack = []
    cur = root
    while stack or cur:
        while cur:                 # 一路向左，把路径压栈
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()          # 弹出 = 中序访问到一个节点
        k -= 1                     # 数掉一个
        if k == 0:                 # 正好第 k 个，立即返回
            return cur.val
        cur = cur.right            # 转向右子树
    return -1                      # 理论不会到达（k 合法时）
```

### 思路小结

外层 `while` 配合"内层一路向左 + 弹出 + 转右"构成迭代中序骨架。计数器 `k` 一旦归零立刻返回，避免无谓遍历。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(h + k)$ | 先下行到最左（$O(h)$），再弹出 k 个节点。最坏 $O(n)$，但 k 小时远快于暴力。 |
| **空间** | $O(h)$ | 栈中最多存一条从根到最左叶的路径，长度为树高 h。 |

> **对比暴力 $O(n)$ 时间 + $O(n)$ 空间**：迭代中序在 k 较小时显著更优，且空间省去整个数组。

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **k 的 1-based**：第 k 小对应下标 `k-1`，迭代时 `k` 减到 0 才命中，别差一。
2. **递归忘记提前停**：纯递归中序若不加"找到即抛出/返回"机制，仍会遍历完整棵树，等于退化为暴力。
3. **空树 / k 越界**：题目保证 `1 ≤ k ≤ 节点数`，但工程中应防御。

### 🔍 面试官可能的追问（Follow-up）⭐高频

1. **「如果 BST 频繁被修改（插入/删除），且要多次查询第 k 小，如何优化？」**
   → 在每个节点维护"以它为根的子树节点数 `count`"。查询时用 count 做"带计数的二分下降"：若左子树 count ≥ k 走左；若 == k-1 命中根；否则 `k -= 左count+1` 走右。单次查询 $O(h)$，修改时 $O(h)$ 维护 count。

2. **「第 k 大呢？」**
   → 反中序遍历（右→根→左）数 k 个，或 `第 (n-k+1) 小`。

### 🔗 关联题目

- **LeetCode 94** 中序遍历（基础模板，见 `leetcode_94_inorder_traversal.md`）
- **LeetCode 98** 验证 BST（同样利用中序升序，见 `leetcode_98_validate_bst.md`）
- **LeetCode 215** 数组中第 K 大（堆 / 快速选择，非 BST）
