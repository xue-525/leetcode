# LeetCode 105 - 从前序与中序遍历序列构造二叉树（Construct Binary Tree from Preorder and Inorder Traversal）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 105 |
| 难度 | 🟡 Medium |
| 标签 | 树、数组、哈希表、分治、二叉树 |

给定两个数组 `preorder`（前序遍历）和 `inorder`（中序遍历，**无重复值**），重建出原二叉树并返回根节点。

> **核心本质**：一句话——**前序的第一个元素必是根；拿这个根去中序里切一刀，左边是左子树、右边是右子树**。前序告诉你"谁是根"，中序告诉你"根的左右各有多少节点"。然后对左右两段递归。本质是**分治**，配合**哈希表把"在中序里定位根"从 $O(n)$ 降到 $O(1)$**。

**示例：**
```
输入：preorder = [3, 9, 20, 15, 7], inorder = [9, 3, 15, 20, 7]
输出：[3, 9, 20, null, null, 15, 7]
```

---

## 二、核心知识点突破

### 1. 两种遍历的信息互补

- **前序** `根 左 右`：开头第一个一定是当前子树的**根**。
- **中序** `左 根 右`：根把序列分成"左子树（根左边全部）"和"右子树（根右边全部）"。

结合：前序定位根 → 中序定位根的位置 → 算出左子树节点数 → 在前序里也切出左右两段 → 递归。

### 2. 切分的下标推导（最易错处）

设当前子树在中序里区间 `[in_lo, in_hi]`，在前序里区间 `[pre_lo, pre_hi]`。
- 根 = `preorder[pre_lo]`。
- 设根在中序的位置 `idx`，则**左子树大小** `left_size = idx - in_lo`。
- 左子树：前序 `[pre_lo+1, pre_lo+left_size]`，中序 `[in_lo, idx-1]`。
- 右子树：前序 `[pre_lo+left_size+1, pre_hi]`，中序 `[idx+1, in_hi]`。

`left_size` 是连接两个数组下标的桥梁，推错就全乱。

### 3. 哈希表加速定位

每次在中序里线性找根的位置是 $O(n)$，n 次递归就 $O(n^2)$。预先用哈希表 `{值: 中序下标}` 记录，定位降到 $O(1)$，整体 $O(n)$。题目保证无重复值，哈希表才成立。

---

## 三、简单粗暴解法（次优解 / 切片 + 线性查找）

### 思路拆解

最贴近定义的写法：前序首元素是根，用 `inorder.index(root)` 线性找到它在中序的位置，然后用**切片**把前序、中序各切成左右两段，递归。代码短、几乎照抄定义。

### Python3 代码

```python
from typing import List, Optional


def build_tree_naive(preorder: List[int], inorder: List[int]) -> Optional["TreeNode"]:
    if not preorder:                       # 空 -> 空树
        return None
    root_val = preorder[0]                 # 前序首元素是根
    root = TreeNode(root_val)
    idx = inorder.index(root_val)          # ★ 线性查找，O(n)
    # 中序 idx 左边是左子树，右边是右子树
    root.left = build_tree_naive(preorder[1:idx + 1], inorder[:idx])
    root.right = build_tree_naive(preorder[idx + 1:], inorder[idx + 1:])
    return root
```

### 瓶颈分析

两处开销叠加：

1. **`inorder.index()` 每次 $O(n)$**，最坏（斜树）共 n 次 → $O(n^2)$。
2. **切片每层复制子数组**，又是 $O(n^2)$ 的时间与空间。

数据量上千就明显变慢。它胜在直观，适合先理解分治结构；最优解用**哈希表 + 下标传递**消除这两处浪费。

---

## 四、最优解法思路（哈希表 + 下标分治，Python3）

### 人类思考过程

1. 把"在中序里找根的位置"预存成哈希表，$O(1)$ 查。
2. 不切片，只传 `[pre_lo, pre_hi]` 和 `[in_lo, in_hi]` 四个下标。
3. 算出 `left_size` 来切前序，递归左右。

### 代码

```python
from typing import List, Optional


def build_tree(preorder: List[int], inorder: List[int]) -> Optional["TreeNode"]:
    idx_in = {val: i for i, val in enumerate(inorder)}   # 值 -> 中序下标

    def build(pre_lo, pre_hi, in_lo, in_hi):
        if pre_lo > pre_hi:                # 空区间
            return None
        root_val = preorder[pre_lo]        # 前序首元素是根
        root = TreeNode(root_val)
        idx = idx_in[root_val]             # O(1) 定位根在中序的位置
        left_size = idx - in_lo            # 左子树节点数
        root.left = build(pre_lo + 1, pre_lo + left_size,
                          in_lo, idx - 1)
        root.right = build(pre_lo + left_size + 1, pre_hi,
                           idx + 1, in_hi)
        return root

    return build(0, len(preorder) - 1, 0, len(inorder) - 1)
```

### 思路小结

哈希表把定位降到 $O(1)$，下标传递避免切片。每个节点创建一次，整体线性。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(n)$ | 建哈希表 $O(n)$ + 每节点 $O(1)$ 定位创建。 |
| **空间** | $O(n)$ | 哈希表 $O(n)$ + 递归栈 $O(h)$（最坏 $O(n)$）。 |

> **对比暴力 $O(n^2)$**：哈希表消除线性查找、下标消除切片复制，是标准最优写法。

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **`left_size` 下标推导**：本题头号坑。务必用 `idx - in_lo`（相对当前区间），不是 `idx`。
2. **空输入**：返回 `None`；递归出口是 `pre_lo > pre_hi`。
3. **有重复值**：`inorder.index` 和哈希表都会出错——本题前提是无重复，若有重复需额外信息无法唯一重建。
4. **前序后序无法唯一重建**：仅有前序+后序时树形不唯一（缺中序定不了左右划分）。

### 🔍 面试官可能的追问（Follow-up）

1. **「从中序 + 后序重建（LeetCode 106）？」**
   → 后序最后一个是根，思路对称：`postorder[-1]` 定根，中序切左右，注意后序的切分下标。

2. **「从前序 + 后序重建（LeetCode 889）？」**
   → 答案不唯一，需约定（如假设每个节点要么 0 个要么 2 个孩子），用前序次元素在后序中的位置定左子树范围。

3. **「能否不用哈希、不用递归，纯迭代 + 栈构造？」**
   → 可以，用栈维护"待挂右孩子"的祖先链，是经典进阶写法。

### 🔗 关联题目

- **LeetCode 106** 中序+后序构造（对称）
- **LeetCode 889** 前序+后序构造
- **LeetCode 108** 有序数组转 BST（同为分治建树，见 `leetcode_108_sorted_array_to_bst.md`）
- **LeetCode 94** 中序遍历（理解三种序，见 `leetcode_94_inorder_traversal.md`）
