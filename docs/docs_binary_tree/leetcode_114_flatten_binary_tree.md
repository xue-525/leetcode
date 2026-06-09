# LeetCode 114 - 二叉树展开为链表（Flatten Binary Tree to Linked List）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 114 |
| 难度 | 🟡 Medium |
| 标签 | 栈、树、深度优先搜索、链表、二叉树 |

将二叉树**原地**展开为一个"链表"：展开后所有节点都只用 `right` 指针串联，`left` 全部置 `None`，且节点顺序与**前序遍历**一致。

> **核心本质**：一句话——**把树按前序遍历顺序"拉直"成只往右的链**。难点不在遍历，而在"**原地 $O(1)$ 空间**"地完成。最优解是一个绝妙的技巧：对每个有左子树的节点，**找到其左子树的最右节点（前序中左子树最后一个）**，把右子树接到它后面，再把左子树整体挪到右边——形如"线索化"。这被称为 **Morris 前序变体**。

**示例：**
```
输入：root = [1, 2, 5, 3, 4, null, 6]
输出：[1, null, 2, null, 3, null, 4, null, 5, null, 6]
       （1->2->3->4->5->6，全靠 right 串联）
```

---

## 二、核心知识点突破

### 1. 前序顺序：根 → 左 → 右

展开后的链表顺序 = 前序遍历顺序。对节点 `1`，前序是 `1,2,3,4,5,6`。关键观察：节点 `1` 的右子树 `5` 在链表里排在"整个左子树 `2,3,4`"之后。

### 2. 核心技巧：左子树最右节点是"缝合点"

对任一有左子树的节点 `cur`：
- 它的左子树在前序里紧跟在 `cur` 之后。
- 左子树的**最右节点**（沿 `right` 走到底）是左子树前序的**最后一个**节点。
- 所以把 `cur` 原来的右子树，接到"左子树最右节点"的 `right` 上，顺序就对了。
- 然后把左子树整体搬到 `cur.right`，并令 `cur.left = None`。

```
   1                1
  / \                \
 2   5     ==>        2
/ \   \                \
3  4   6                3
                         \
                          4
                           \
                            5
                             \
                              6
```

### 3. 三种实现层次

- **暴力**：前序遍历存节点列表，再重新串 `right`（$O(n)$ 额外空间）。
- **递归/栈**：模拟前序，边走边接（$O(h)$ 栈空间）。
- **Morris 变体**：上面的"缝合点"技巧，**$O(1)$ 额外空间**，最优。

---

## 三、简单粗暴解法（次优解 / 前序遍历存列表再串接）

### 思路拆解

最符合直觉的两步走：① 先做一次标准前序遍历，把所有节点**按顺序**收集到一个列表 `nodes`；② 再遍历这个列表，把前一个节点的 `left` 置空、`right` 指向后一个节点。思路清晰，几乎不会写错。

### Python3 代码

```python
from typing import List, Optional


def flatten_naive(root: Optional["TreeNode"]) -> None:
    if root is None:
        return
    nodes: List["TreeNode"] = []

    def preorder(node):
        if node is None:
            return
        nodes.append(node)        # 根
        preorder(node.left)       # 左
        preorder(node.right)      # 右

    preorder(root)
    for i in range(len(nodes) - 1):
        nodes[i].left = None              # 左指针清空
        nodes[i].right = nodes[i + 1]     # 右指针接下一个
    nodes[-1].left = None
    nodes[-1].right = None
```

### 瓶颈分析

完全正确、极易理解，但**额外用了 $O(n)$ 的列表**存所有节点引用，外加递归栈 $O(h)$。题目特意强调"**原地（in-place）**"展开，面试官想看的正是你能否把空间压到 $O(1)$。所以这是"能过但不够漂亮"的解，最优解用 Morris 技巧把额外空间降到 $O(1)$。

---

## 四、最优解法思路（Morris 变体，$O(1)$ 空间，Python3）

### 人类思考过程

1. 从根开始用一个指针 `cur` 往右走。
2. 每到一个节点：如果它**有左子树**，找到左子树的最右节点 `pre`，把 `cur` 的右子树接到 `pre.right`，再把左子树搬到 `cur.right`，左指针清空。
3. 然后 `cur = cur.right` 继续。没有左子树就直接往右走。

### 代码

```python
from typing import Optional


def flatten(root: Optional["TreeNode"]) -> None:
    cur = root
    while cur:
        if cur.left:                       # 有左子树才需要缝合
            pre = cur.left
            while pre.right:               # 找左子树的最右节点
                pre = pre.right
            pre.right = cur.right          # 把原右子树接到缝合点后
            cur.right = cur.left           # 左子树整体搬到右边
            cur.left = None                # 清空左指针
        cur = cur.right                    # 前进到下一个（已是前序顺序）
```

### 思路小结

每个节点最多被 `cur` 访问一次、被"找最右"扫描一次，整体仍是线性。不用任何辅助容器或递归栈，真正的 $O(1)$ 额外空间。

### 备选：反前序递归（更好记）

```python
def flatten_reverse(root):
    prev = None
    def dfs(node):           # 按 右 -> 左 -> 根 的逆前序访问
        nonlocal prev
        if node is None:
            return
        dfs(node.right)
        dfs(node.left)
        node.right = prev    # 当前节点的 right 指向"已处理好的后继"
        node.left = None
        prev = node
    dfs(root)
```

这个版本用 $O(h)$ 栈，但逻辑极好记：**逆着前序（右、左、根）走，每次把当前节点接到已串好的链表头部**。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(n)$ | Morris 版每个节点被访问 + 至多被"找最右"扫一次，均摊线性。 |
| **空间** | $O(1)$ | Morris 变体只用常数个指针，不用栈/列表。（反前序递归版为 $O(h)$。） |

> **对比暴力 $O(n)$ 空间**：Morris 技巧把存节点的列表彻底省掉，满足"原地"要求。

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **空树 / 单节点**：直接返回，无需展开。
2. **缝合点找错**：必须找**左子树**的最右节点（沿 `right` 到底），不是整棵树的。
3. **忘记清空 `left`**：展开后所有 `left` 必须为 `None`，否则不符合"链表"定义。
4. **接的顺序反了**：先把原右子树接到缝合点，再把左子树搬到右边——顺序写反会丢节点或成环。

### 🔍 面试官可能的追问（Follow-up）

1. **「为什么 Morris 是 $O(1)$ 空间却还能 $O(n)$ 时间？」**
   → 虽然"找最右"看似嵌套循环，但每条右边链最多被遍历常数次，均摊后总扫描次数线性。

2. **「展开成前序、中序、后序的链表分别怎么做？」**
   → 改变缝合/串接的时机。本题前序最自然；其它序需调整 `prev` 更新位置。

3. **「能否展开成双向链表（保留 left 作前驱）？」**
   → 把 `left` 设为前驱节点即可，类似 BST 转双向链表（LeetCode 426）。

### 🔗 关联题目

- **LeetCode 94** 前序/中序遍历基础（见 `leetcode_94_inorder_traversal.md`）
- **LeetCode 426** 将 BST 转为有序双向链表（同类原地改指针）
- **LeetCode 430** 扁平化多级双向链表
