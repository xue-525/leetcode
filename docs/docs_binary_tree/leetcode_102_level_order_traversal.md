# LeetCode 102 - 二叉树的层序遍历（Binary Tree Level Order Traversal）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 102 |
| 难度 | 🟡 Medium |
| 标签 | 树、广度优先搜索 BFS、二叉树、队列 |

给定二叉树根节点 `root`，返回其节点值的**层序遍历**结果（即逐层、从左到右访问所有节点），结果是一个**二维数组**——每一层一个子数组。

> **核心本质**：本题是 **BFS（广度优先搜索）的模板题**。题眼在于"**按层切分**"——普通 BFS 出队是一个一个混在一起的，而本题要求把同一层的节点收集成一组。诀窍是**在每轮循环开始时先冻结当前队列长度 `len(q)`**，这个数字就是"当前这一层有多少个节点"，只处理这么多个，处理完正好是一层。一句话——**队列做 BFS，用 `for _ in range(len(q))` 把每一层框出来**。

**示例：**
```
输入：root = [3, 9, 20, null, null, 15, 7]
输出：[[3], [9, 20], [15, 7]]
```

---

## 二、核心知识点突破

### 1. 为什么 BFS 用队列（FIFO）

层序遍历的天然顺序是"先进先出"：根先入队，弹出根时把它的孩子（第二层）压到队尾；等第一层弹完，队列里正好剩第二层，再弹第二层时又把第三层压进去……队列的 FIFO 特性保证了"**先到的层先被处理**"。Python 用 `collections.deque` 实现 $O(1)$ 的两端操作，**不要用 `list.pop(0)`**（那是 $O(n)$）。

### 2. "按层切分"的关键技巧

```python
while q:
    level_size = len(q)          # ★ 关键：先冻结当前层节点数
    level = []
    for _ in range(level_size):  # 只弹这么多，正好一层
        node = q.popleft()
        level.append(node.val)
        if node.left:  q.append(node.left)
        if node.right: q.append(node.right)
    res.append(level)
```

为什么必须先存 `level_size`？因为循环体里会往 `q` 里 `append` 下一层的节点，`len(q)` 会动态变大。必须**在循环外先固定住**，否则 `for` 会把下一层也吞进当前层。

### 3. DFS 也能做层序（按深度归档）

层序遍历表面是 BFS 专属，其实 DFS 也能完成：递归时携带"当前深度 `depth`"，把节点值塞进 `res[depth]` 这个桶里即可。这揭示了**层序 ≠ BFS**，层序只是一种"结果的组织方式"。

---

## 三、简单粗暴解法（次优解 / DFS 按深度归档）

### 思路拆解

最直觉的"非队列"做法：用 DFS（前序遍历），递归函数额外带一个 `depth` 参数。每访问一个节点，就把它的值追加到 `res[depth]`。如果 `depth` 这一层还没建过桶（`depth == len(res)`），就先 `append` 一个空列表。因为前序遍历总是"先左后右"，同一层节点入桶顺序天然就是从左到右。

### Python3 代码

```python
from typing import List, Optional


def level_order_dfs(root: Optional["TreeNode"]) -> List[List[int]]:
    res: List[List[int]] = []

    def dfs(node, depth):
        if node is None:
            return
        if depth == len(res):       # 第一次到达这一深度，开新桶
            res.append([])
        res[depth].append(node.val)  # 把值丢进对应层的桶
        dfs(node.left, depth + 1)    # 先左：保证同层从左到右
        dfs(node.right, depth + 1)

    dfs(root, 0)
    return res
```

### 瓶颈分析

这个解法**时间复杂度同样是 $O(n)$，并不慢**，逻辑也很巧妙。它"次优"的地方主要在于：

1. **空间是递归栈 $O(h)$**，最坏（斜树）退化为 $O(n)$，且深树可能**栈溢出**（Python 默认递归深度约 1000）。
2. **不符合层序遍历的"语义直觉"**：面试官考 102 通常想看你写标准 BFS 模板。用 DFS 虽然对，但如果接下来追问"之字形遍历""每层平均值""找每层最右节点（199 题）"，BFS 模板改起来更顺手，DFS 归档法会显得别扭。

所以它是一个完全正确、值得展示的"另类解"，但**面试首选仍是 BFS**。

---

## 四、最优解法思路（BFS 队列，Python3）

### 人类思考过程

1. 我要"一层一层"地输出 → 自然想到队列：弹出当前节点时，把它的孩子排到队尾。
2. 但怎么知道"一层弹完了"？→ **进入这一层之前，队列里的节点数恰好就是这一层的全部**。先记下这个数 `k`，只弹 `k` 次。
3. 弹这 `k` 个的过程中产生的孩子（下一层）会堆在队尾，等下一轮 `while` 再处理。

### 代码

```python
from collections import deque
from typing import List, Optional


def level_order(root: Optional["TreeNode"]) -> List[List[int]]:
    if root is None:                     # 边界：空树返回 []
        return []
    res: List[List[int]] = []
    q = deque([root])                    # 队列初始放根
    while q:
        level_size = len(q)              # ★ 冻结当前层节点数
        level = []
        for _ in range(level_size):      # 精确弹出一整层
            node = q.popleft()
            level.append(node.val)
            if node.left:                # 左孩子入队（下一层）
                q.append(node.left)
            if node.right:               # 右孩子入队（下一层）
                q.append(node.right)
        res.append(level)                # 当前层收集完毕
    return res
```

### 思路小结

`while q` 控制"还有没有下一层"，内层 `for` 精确处理"当前这一层"。两层循环各司其职，是所有"按层 BFS"题目的通用骨架。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(n)$ | 每个节点恰好入队、出队各一次。 |
| **空间** | $O(n)$ | 队列最多同时容纳一整层节点；满二叉树最后一层约 $n/2$ 个，故为 $O(n)$。结果数组不计入额外空间。 |

> **DFS 解法对比**：时间同为 $O(n)$，但空间是递归栈 $O(h)$，平衡树 $O(\log n)$ 反而更省，斜树则 $O(n)$ 且有栈溢出风险。

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **空树**：`root is None` 直接返回 `[]`，否则 `deque([None])` 会在 `node.val` 处报错。
2. **忘记冻结 `level_size`**：直接写 `for _ in range(len(q))` 看似一样，但若在循环里反复求 `len(q)` 会把下一层也算进来，分层错乱。
3. **用 `list.pop(0)` 当队列**：功能对但每次 $O(n)$，整体退化到 $O(n^2)$，必须用 `deque.popleft()`。
4. **单节点**：返回 `[[root.val]]`，注意是二维。

### 🔍 面试官可能的追问（Follow-up）

1. **「之字形层序遍历（LeetCode 103）？」**
   → 同款 BFS，加一个 `left_to_right` 布尔标志，奇数层把 `level` 反转（或用 `deque` 两端插入）后再追加。

2. **「只返回每层最右边的节点（LeetCode 199 右视图）？」**
   → BFS 时每层只取 `for` 循环的最后一个；或 DFS 时优先访问右子树，每个深度第一次到达的就是右视图。

3. **「返回每一层的平均值（LeetCode 637）？」**
   → 把 `level.append(node.val)` 换成累加求和，最后 `sum/level_size`。

### 🔗 关联题目

- **LeetCode 104** 最大深度（BFS 数层数即是深度，见 `leetcode_104_max_depth.md`）
- **LeetCode 199** 二叉树右视图（层序变体）
- **LeetCode 103** 之字形层序遍历
- **LeetCode 107** 自底向上层序（结果 `reverse` 即可）
