# LeetCode 98 - 验证二叉搜索树（Validate Binary Search Tree）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 98 |
| 难度 | 🟡 Medium |
| 标签 | 树、深度优先搜索、二叉搜索树、二叉树 |

判断给定二叉树是否是**合法的二叉搜索树（BST）**。BST 定义：每个节点的**左子树所有节点**都严格小于它，**右子树所有节点**都严格大于它（左右子树同样是 BST）。

> **核心本质**：本题最大的陷阱是把"BST"误解为"**节点 > 左孩子且 < 右孩子**"——这是错的！约束是**整棵左子树**而非仅左孩子。两种正确武器：① **中序遍历**——BST 的中序遍历必然是**严格递增**序列，只要遍历时发现"当前值 ≤ 上一个值"就非法；② **上下界递归**——向下递归时给每个节点传一个合法区间 `(low, high)`，左子树收紧上界，右子树抬高下界。一句话——**中序必递增，或带着区间往下递归**。

**示例：**
```
输入：root = [5, 1, 4, null, null, 3, 6]
输出：false   （节点 3、6 在 5 的右子树却 ≤ 5，3 < 5 非法）
```

---

## 二、核心知识点突破

### 1. 经典错误：只比较父子是不够的

很多人写出：`node.left.val < node.val < node.right.val` 就返回 true。但反例 `[5,1,4,null,null,3,6]` 中，`4` 的左孩子 `3 < 4`、右孩子 `6 > 4`，局部都满足，但 `3` 整体上属于 `5` 的右子树却 `< 5`，**全局非法**。这说明：**约束是祖先链上的，不是局部的**。

### 2. 武器一：中序遍历 = 严格递增

BST 的定义等价于"**中序遍历得到严格递增序列**"。所以最稳的判定：中序遍历过程中维护"前一个访问值 `prev`"，一旦 `当前值 <= prev` 即返回 false。注意是 `<=`（严格递增，BST 不允许重复值）。

### 3. 武器二：上下界递归

每个节点都有一个"它必须落在的开区间 `(low, high)`"：
- 根节点区间 `(-∞, +∞)`。
- 走到**左孩子**：上界收紧为父值 → `(low, node.val)`。
- 走到**右孩子**：下界抬高为父值 → `(node.val, high)`。

只要节点值不在自己的区间内，立即非法。这把"祖先约束"显式地用区间往下传递。

### 4. 整型边界注意

用 `float('-inf')` / `float('inf')` 当初始上下界最安全，避免节点值正好等于 `INT_MIN`/`INT_MAX` 时的边界 bug。

---

## 三、简单粗暴解法（次优解 / 中序遍历存数组再判断）

### 思路拆解

最无脑直接的做法：**先完整中序遍历，把所有值收集进一个列表，然后检查这个列表是不是严格递增**。两步分开，思维负担最小——先不管怎么判断，先把序列拿到手，再 `all(arr[i] < arr[i+1])` 扫一遍。

### Python3 代码

```python
from typing import List, Optional


def is_valid_bst_naive(root: Optional["TreeNode"]) -> bool:
    vals: List[int] = []

    def inorder(node):
        if node is None:
            return
        inorder(node.left)
        vals.append(node.val)     # 中序：左 -> 根 -> 右
        inorder(node.right)

    inorder(root)
    # 严格递增检查：任意相邻必须前 < 后
    return all(vals[i] < vals[i + 1] for i in range(len(vals) - 1))
```

### 瓶颈分析

1. **额外 $O(n)$ 空间**存整个中序序列，而其实我们只需要"上一个值"。
2. **无法提前剪枝**：即使第 2 个节点就违规，也要先把整棵树遍历完、建完数组才发现。最优解能在发现违规的瞬间 `return False`，对"刚开头就非法"的大树快得多。

它正确、好懂，适合先写出来确认思路，再优化掉数组。

---

## 四、最优解法思路（Python3）

### 解法 A：中序遍历，只记 prev（推荐）

```python
def is_valid_bst(root: Optional["TreeNode"]) -> bool:
    prev = float('-inf')          # 上一个中序访问到的值

    def inorder(node) -> bool:
        nonlocal prev
        if node is None:
            return True
        if not inorder(node.left):    # 左子树非法，直接短路
            return False
        if node.val <= prev:          # 必须严格大于前一个值
            return False
        prev = node.val               # 更新 prev
        return inorder(node.right)    # 继续验证右子树

    return inorder(root)
```

### 解法 B：上下界递归（更直观）

```python
def is_valid_bst_bounds(root: Optional["TreeNode"]) -> bool:
    def check(node, low, high) -> bool:
        if node is None:
            return True
        if not (low < node.val < high):   # 必须落在开区间内
            return False
        # 左子树上界收紧为 node.val，右子树下界抬高为 node.val
        return check(node.left, low, node.val) and \
               check(node.right, node.val, high)

    return check(root, float('-inf'), float('inf'))
```

### 思路小结

解法 A 把"严格递增"利用到极致，只需一个 `prev` 变量，空间 $O(h)$；解法 B 把"祖先约束"显式化为区间，逻辑最贴近 BST 定义。两者都能在违规处**立即短路返回**。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(n)$ | 每个节点至多访问一次（最坏遍历全树）。 |
| **空间** | $O(h)$ | 递归栈深度 = 树高；平衡树 $O(\log n)$，斜树 $O(n)$。最优解省掉了暴力解的 $O(n)$ 数组。 |

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **只比较父子**：本题头号陷阱，必须用区间或中序保证**全局**有序。
2. **严格 vs 非严格**：BST 不允许重复值，判定用 `<=` / `<`（严格），写成 `<` 误判的反例：`[2,2,2]` 应为 false。
3. **整型极值**：节点值可能是 `INT_MIN`/`INT_MAX`，用 `float('-inf')/float('inf')` 当哨兵最稳。
4. **空树**：约定为合法 BST，返回 `True`。
5. **单节点**：恒合法。

### 🔍 面试官可能的追问（Follow-up）

1. **「如果允许重复值（左 ≤ 当前）怎么改？」**
   → 把严格不等号放宽，并明确重复值放左还是右，区间或 prev 的判断相应改 `<` 为 `<=`。

2. **「能否不用递归，用迭代中序？」**
   → 用显式栈模拟中序遍历，同样维护 `prev`，空间仍 $O(h)$ 但避免栈溢出。

3. **「恢复一棵被交换了两个节点的 BST（LeetCode 99）？」**
   → 中序遍历找出两个逆序对对应的错误节点，交换其值。

### 🔗 关联题目

- **LeetCode 94** 中序遍历（本题的遍历基础，见 `leetcode_94_inorder_traversal.md`）
- **LeetCode 230** BST 第 K 小（中序第 k 个，见 `leetcode_230_kth_smallest_bst.md`）
- **LeetCode 99** 恢复二叉搜索树
- **LeetCode 700/701** BST 中的搜索 / 插入
