# LeetCode 199 - 二叉树的右视图（Binary Tree Right Side View）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 199 |
| 难度 | 🟡 Medium |
| 标签 | 树、深度优先搜索、广度优先搜索、二叉树 |

想象你站在二叉树的**右侧**，返回从上到下你**能看到的节点值**（每层最右边那个节点）。

> **核心本质**：一句话——**右视图 = 每一层最右边的那个节点**。两条路：① **BFS 层序**，每层只取最后一个；② **DFS 优先走右子树**，每个深度第一次被访问到的节点就是该层最右。本质还是 [[leetcode_102_level_order_traversal.md]] 的变体，只是"每层只保留一个"。

**示例：**
```
输入：root = [1, 2, 3, null, 5, null, 4]
输出：[1, 3, 4]
```

---

## 二、核心知识点突破

### 1. "右视图"严格定义

每一层从右往左看，第一个挡住视线的节点。注意：**不是每个节点的右孩子**——如果某层最右的节点没有右孩子，看到的就是它本身；如果右子树缺失，左子树的节点也可能"露出来"被看到。所以必须**按层取最右**，而非简单沿右指针走。

反例：`[1,2,3,null,5,null,4]` 第三层只有 `5`(2的右)和 `4`(3的右)，看到的是 `4`；但若是 `[1,2,3,4]`，第三层只有 `4`(2的左孩子)，右视图第三层就是 `4`——左孩子也能被看到。

### 2. BFS 视角：每层最后一个

层序遍历时，`for` 循环处理一整层，循环到**最后一次**（`i == level_size-1`）的那个节点就是该层最右，记录它。

### 3. DFS 视角：先右后左，记录每层首次到达

DFS 时**先递归右子树、再递归左子树**，并携带 `depth`。维护一个"已记录的最大深度"，当某节点的 `depth == len(res)`（即这一深度第一次被访问），它一定是该层最右的（因为右子树先走），记录之。

---

## 三、简单粗暴解法（次优解 / 完整层序后取每层末尾）

### 思路拆解

最省脑子的写法：直接套用 LeetCode 102 的完整层序遍历，得到二维数组 `levels`（每层所有值），最后对每一层取最后一个元素 `level[-1]`。先把所有层都完整建出来，再筛。

### Python3 代码

```python
from collections import deque
from typing import List, Optional


def right_side_view_naive(root: Optional["TreeNode"]) -> List[int]:
    if root is None:
        return []
    levels: List[List[int]] = []
    q = deque([root])
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        levels.append(level)
    return [level[-1] for level in levels]   # 每层取最右
```

### 瓶颈分析

时间仍是 $O(n)$，但它**额外存下了每一层的所有节点值**（$O(n)$ 空间），而我们最终每层只要一个。当树很"宽"（满二叉树最后一层近 $n/2$ 个节点）时，这些中间值纯属浪费。最优解在遍历时**只保留每层最右那一个**，空间可降到 $O(直径/高度)$ 级别。

---

## 四、最优解法思路（Python3）

### 解法 A：BFS，每层只记最后一个（推荐）

```python
from collections import deque
from typing import List, Optional


def right_side_view(root: Optional["TreeNode"]) -> List[int]:
    if root is None:
        return []
    res: List[int] = []
    q = deque([root])
    while q:
        level_size = len(q)
        for i in range(level_size):
            node = q.popleft()
            if i == level_size - 1:    # 该层最后一个 = 最右
                res.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
    return res
```

### 解法 B：DFS，先右后左，记录每层首达

```python
def right_side_view_dfs(root: Optional["TreeNode"]) -> List[int]:
    res: List[int] = []

    def dfs(node, depth):
        if node is None:
            return
        if depth == len(res):       # 该深度第一次被访问 -> 最右
            res.append(node.val)
        dfs(node.right, depth + 1)  # ★ 先右：保证右边先被记录
        dfs(node.left, depth + 1)

    dfs(root, 0)
    return res
```

### 思路小结

BFS 解法不存整层，只在 `i == level_size-1` 时记一个值；DFS 解法靠"先右后左 + 首达即记"自动锁定每层最右。两者都 $O(n)$ 时间。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(n)$ | 每个节点访问一次。 |
| **空间** | BFS $O(n)$ / DFS $O(h)$ | BFS 队列最宽一层 $O(n)$；DFS 仅递归栈 $O(h)$，平衡树更省。结果数组 $O(h)$ 不计。 |

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **误以为"右视图 = 沿右指针一路走"**：右子树缺失时左孩子会露出来，必须按层取最右。
2. **空树**：返回 `[]`。
3. **DFS 写成先左后右**：那样记录的会是左视图，务必**先右后左**。
4. **左视图（LeetCode 类似）**：BFS 取每层第一个 `i == 0`，或 DFS 先左后右。

### 🔍 面试官可能的追问（Follow-up）

1. **「左视图怎么求？」**
   → BFS 取每层第一个；DFS 先左后右、首达即记。

2. **「俯视图 / 底视图（按列）？」**
   → 那是 LeetCode 314/987 垂序遍历，需按列坐标 BFS，是另一类问题。

3. **「BFS 和 DFS 哪个更优？」**
   → 时间相同；空间上 DFS 在平衡树更省（$O(\log n)$ vs $O(n)$），但深斜树有栈溢出风险，按场景权衡。

### 🔗 关联题目

- **LeetCode 102** 层序遍历（本题骨架，见 `leetcode_102_level_order_traversal.md`）
- **LeetCode 513** 找树左下角的值
- **LeetCode 637** 二叉树的层平均值
