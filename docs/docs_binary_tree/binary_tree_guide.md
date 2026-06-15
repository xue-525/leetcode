# 二叉树刷题总纲：核心概念、题型套路与常用代码

## 一、先把二叉树想清楚

二叉树题的本质不是“背很多题”，而是反复回答三个问题：

1. 当前节点要做什么？
2. 左右子树能给我什么信息？
3. 我应该把什么信息返回给父节点？

只要抓住这三问，绝大多数二叉树题都会落到 **DFS 递归**、**BFS 层序**、**BST 中序性质**、**分治构造** 这几类框架里。

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

常见变量含义：

| 名称 | 含义 |
|------|------|
| `root` | 整棵树的根节点 |
| `node` | 当前递归处理的节点 |
| `left` / `right` | 左右子树递归返回的结果 |
| `depth` | 当前深度或层数 |
| `height` | 当前节点到叶子的高度 |
| `res` | 最终答案列表 |
| `ans` / `best` | 全局最优答案 |

---

## 二、二叉树最核心的两种遍历

### 1. DFS：深度优先，适合“子树给父节点答案”

DFS 的核心是递归。它特别适合求深度、高度、路径、直径、最大路径和、最近公共祖先等问题。

```python
def dfs(node):
    if node is None:
        return 基础值

    left = dfs(node.left)
    right = dfs(node.right)

    return 根据 node、left、right 合并出的结果
```

DFS 三种访问顺序：

| 遍历 | 顺序 | 典型用途 |
|------|------|----------|
| 前序 | 根 -> 左 -> 右 | 复制树、翻转树、路径记录、自顶向下传参 |
| 中序 | 左 -> 根 -> 右 | BST 相关题，验证 BST，第 K 小 |
| 后序 | 左 -> 右 -> 根 | 求高度、直径、最大路径和、LCA、树形 DP |

一句话记忆：

- **前序**：先处理自己，再处理孩子。
- **中序**：BST 的升序密码。
- **后序**：先拿到孩子答案，再决定当前节点答案。

### 2. BFS：广度优先，适合“按层处理”

BFS 用队列，核心工具是 `collections.deque`。

```python
from collections import deque

def bfs(root):
    if root is None:
        return []

    q = deque([root])
    res = []

    while q:
        level_size = len(q)      # 冻结当前层节点数
        level = []

        for _ in range(level_size):
            node = q.popleft()   # 从队头弹出
            level.append(node.val)

            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)

        res.append(level)

    return res
```

`level_size = len(q)` 是层序遍历的灵魂：进入当前轮时，队列里正好是这一层的所有节点。循环中加入的是下一层节点，不能混到当前层里。

---

## 三、递归题的通用思考模板

### 1. “求整棵树答案 = 左子树答案 + 右子树答案 + 当前节点贡献”

典型题：

- LeetCode 104 最大深度
- LeetCode 543 二叉树直径
- LeetCode 124 最大路径和
- LeetCode 226 翻转二叉树

模板：

```python
def dfs(node):
    if node is None:
        return 0

    left = dfs(node.left)
    right = dfs(node.right)

    return 合并(left, right, node)
```

例：最大深度。

```python
def max_depth(root):
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
```

### 2. “返回值”和“全局答案”要分清

很多 Hard / Medium 树题都有两个量：

- 递归返回值：给父节点继续使用，只能是一条“单边链”或一个局部信息。
- 全局答案：在当前节点处更新，可能同时使用左右两边。

典型题：

- LeetCode 543 二叉树直径
- LeetCode 124 二叉树最大路径和

最大路径和模板：

```python
def max_path_sum(root):
    best = float('-inf')

    def gain(node):
        nonlocal best
        if node is None:
            return 0

        left = max(gain(node.left), 0)
        right = max(gain(node.right), 0)

        best = max(best, node.val + left + right)  # 当前节点当拐点
        return node.val + max(left, right)         # 向父节点只能贡献单边

    gain(root)
    return best
```

易错点：`return` 不能返回 `node.val + left + right`，因为父节点接上来之后路径会分叉，不再是一条合法路径。

---

## 四、常见题型与解法套路

### 题型 1：遍历基础题

代表题：

- LeetCode 94 中序遍历
- LeetCode 144 前序遍历
- LeetCode 145 后序遍历
- LeetCode 102 层序遍历

核心套路：

- 递归遍历：改 `res.append(node.val)` 的位置。
- 迭代遍历：用 `stack` 模拟递归。
- 层序遍历：用 `deque` + `for _ in range(len(q))`。

中序递归：

```python
def inorder(root):
    res = []

    def dfs(node):
        if node is None:
            return
        dfs(node.left)
        res.append(node.val)
        dfs(node.right)

    dfs(root)
    return res
```

中序迭代：

```python
def inorder_iter(root):
    res, stack = [], []
    cur = root

    while cur or stack:
        while cur:
            stack.append(cur)
            cur = cur.left

        cur = stack.pop()
        res.append(cur.val)
        cur = cur.right

    return res
```

### 题型 2：深度、高度、平衡、直径

代表题：

- LeetCode 104 最大深度
- LeetCode 110 平衡二叉树
- LeetCode 543 二叉树直径

核心套路：**后序 DFS 求高度**。

```python
def height(node):
    if node is None:
        return 0

    left = height(node.left)
    right = height(node.right)

    return 1 + max(left, right)
```

直径题多一步：每个节点处用 `left + right` 更新答案。

```python
def diameter(root):
    ans = 0

    def height(node):
        nonlocal ans
        if node is None:
            return 0

        left = height(node.left)
        right = height(node.right)
        ans = max(ans, left + right)

        return 1 + max(left, right)

    height(root)
    return ans
```

### 题型 3：路径类问题

代表题：

- LeetCode 112 路径总和
- LeetCode 113 路径总和 II
- LeetCode 437 路径总和 III
- LeetCode 124 最大路径和

路径题先问：路径必须从根开始吗？必须到叶子吗？能不能拐弯？

| 问法 | 常用解法 |
|------|----------|
| 根到叶路径 | DFS + 回溯 |
| 任意向下路径 | 前缀和 + 哈希表 |
| 可以左右拐弯路径 | 后序 DFS + 全局答案 |

根到叶路径回溯模板：

```python
def path_sum(root, target):
    res, path = [], []

    def dfs(node, remain):
        if node is None:
            return

        path.append(node.val)
        remain -= node.val

        if node.left is None and node.right is None and remain == 0:
            res.append(path[:])      # 必须拷贝
        else:
            dfs(node.left, remain)
            dfs(node.right, remain)

        path.pop()                   # 回溯恢复现场

    dfs(root, target)
    return res
```

### 题型 4：BST 二叉搜索树

BST 的核心性质：

```text
左子树所有节点 < 根 < 右子树所有节点
```

最重要结论：

```text
BST 的中序遍历是严格递增序列
```

代表题：

- LeetCode 98 验证 BST
- LeetCode 230 BST 第 K 小
- LeetCode 235 BST 最近公共祖先
- LeetCode 108 有序数组转 BST

验证 BST：中序 + `prev`。

```python
def is_valid_bst(root):
    prev = float('-inf')

    def inorder(node):
        nonlocal prev
        if node is None:
            return True

        if not inorder(node.left):
            return False

        if node.val <= prev:
            return False
        prev = node.val

        return inorder(node.right)

    return inorder(root)
```

验证 BST：上下界递归。

```python
def is_valid_bst_bounds(root):
    def check(node, low, high):
        if node is None:
            return True
        if not (low < node.val < high):
            return False
        return check(node.left, low, node.val) and check(node.right, node.val, high)

    return check(root, float('-inf'), float('inf'))
```

### 题型 5：最近公共祖先 LCA

代表题：

- LeetCode 236 普通二叉树 LCA
- LeetCode 235 BST 的 LCA

普通二叉树：后序 DFS，让左右子树汇报是否找到 `p` / `q`。

```python
def lowest_common_ancestor(root, p, q):
    if root is None or root is p or root is q:
        return root

    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)

    if left and right:
        return root
    return left or right
```

BST 的 LCA 可以利用大小关系：

```python
def lowest_common_ancestor_bst(root, p, q):
    cur = root
    while cur:
        if p.val < cur.val and q.val < cur.val:
            cur = cur.left
        elif p.val > cur.val and q.val > cur.val:
            cur = cur.right
        else:
            return cur
```

### 题型 6：构造二叉树

代表题：

- LeetCode 105 前序 + 中序构造二叉树
- LeetCode 106 中序 + 后序构造二叉树
- LeetCode 108 有序数组转 BST

前序 + 中序构造：

- 前序第一个是根。
- 中序中根左边是左子树，右边是右子树。
- 用哈希表快速定位根在中序的位置。

```python
def build_tree(preorder, inorder):
    idx = {v: i for i, v in enumerate(inorder)}

    def build(pre_l, pre_r, in_l, in_r):
        if pre_l > pre_r:
            return None

        root_val = preorder[pre_l]
        root = TreeNode(root_val)

        mid = idx[root_val]
        left_size = mid - in_l

        root.left = build(pre_l + 1, pre_l + left_size, in_l, mid - 1)
        root.right = build(pre_l + left_size + 1, pre_r, mid + 1, in_r)

        return root

    return build(0, len(preorder) - 1, 0, len(inorder) - 1)
```

有序数组转 BST：每次取中点当根。

```python
def sorted_array_to_bst(nums):
    def build(l, r):
        if l > r:
            return None

        mid = (l + r) // 2
        root = TreeNode(nums[mid])
        root.left = build(l, mid - 1)
        root.right = build(mid + 1, r)
        return root

    return build(0, len(nums) - 1)
```

---

## 五、二叉树常用 Python 代码知识

### 1. `deque` 队列操作

二叉树 BFS 推荐用 `collections.deque`，不要用 `list.pop(0)`。

```python
from collections import deque

q = deque()
q.append(root)        # 队尾入队
node = q.popleft()    # 队头出队，BFS 最常用
```

常用操作对比：

| 代码 | 含义 | 常见场景 |
|------|------|----------|
| `q.append(x)` | 右侧加入元素 | BFS 加入下一层节点 |
| `q.popleft()` | 左侧弹出元素 | BFS 弹出当前节点 |
| `q.pop()` | 右侧弹出元素 | 当作栈用，或双端队列右侧操作 |
| `q.appendleft(x)` | 左侧加入元素 | 双端队列、之字形遍历 |
| `len(q)` | 当前队列长度 | 冻结当前层节点数 |

关键区别：

```python
q.popleft()   # 队列：先进先出 FIFO
q.pop()       # 栈：后进先出 LIFO
```

BFS 典型用法：

```python
q = deque([root])

while q:
    node = q.popleft()
    if node.left:
        q.append(node.left)
    if node.right:
        q.append(node.right)
```

按层 BFS 典型用法：

```python
while q:
    for _ in range(len(q)):
        node = q.popleft()
        ...
```

### 2. `list` 当栈操作

DFS 迭代一般用列表当栈：

```python
stack = []
stack.append(root)    # 入栈
node = stack.pop()    # 出栈
```

前序遍历迭代：

```python
def preorder_iter(root):
    if root is None:
        return []

    res = []
    stack = [root]

    while stack:
        node = stack.pop()
        res.append(node.val)

        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    return res
```

为什么先压右孩子再压左孩子？因为栈是后进先出，左孩子后压入，下一次会先弹出，从而实现“根 -> 左 -> 右”。

### 3. 空节点判断

推荐：

```python
if node is None:
    return
```

也常见：

```python
if not node:
    return
```

在 LeetCode 的 `TreeNode` 中两者通常都可用，但 `is None` 更明确。

### 4. 叶子节点判断

```python
if node.left is None and node.right is None:
    # node 是叶子节点
```

路径题经常需要判断是否到叶子，例如“根到叶路径和”。

### 5. `nonlocal` 的使用

递归内部要修改外层变量时，需要 `nonlocal`。

```python
def solve(root):
    ans = 0

    def dfs(node):
        nonlocal ans
        if node is None:
            return 0

        left = dfs(node.left)
        right = dfs(node.right)
        ans = max(ans, left + right)

        return 1 + max(left, right)

    dfs(root)
    return ans
```

如果只是往列表里 `append`，通常不需要 `nonlocal`：

```python
res = []

def dfs(node):
    if node is None:
        return
    res.append(node.val)   # 修改列表内容，不是重新绑定 res
```

### 6. 回溯里的 `path[:]`

路径题中保存答案时，要拷贝当前路径。

```python
res.append(path[:])
```

不要写：

```python
res.append(path)
```

因为 `path` 后面还会继续 `append` / `pop`，如果不拷贝，`res` 里保存的会是同一个列表对象，最后结果会被改乱。

### 7. `float('-inf')` 和 `float('inf')`

常用于最大值、最小值、BST 上下界。

```python
best = float('-inf')
low = float('-inf')
high = float('inf')
```

最大路径和这类题不要把 `best` 初始化为 `0`，因为树里可能全是负数。

### 8. 节点比较：`is` 与 `==`

LCA 题里推荐用身份比较：

```python
if node is p or node is q:
    return node
```

`is` 比较的是不是同一个节点对象，`==` 可能只比较值。遇到值重复的树时，`is` 更安全。

---

## 六、二叉树刷题决策表

| 题目特征 | 优先想到 |
|----------|----------|
| 要按层输出、每层平均值、右视图 | BFS + `deque` |
| 要深度、高度、是否平衡 | 后序 DFS |
| 要翻转、复制、展开树 | 前序或后序 DFS |
| 要判断 BST、找第 K 小 | 中序遍历 |
| 要祖先、节点之间关系 | 后序 DFS |
| 要根到叶路径 | DFS + 回溯 |
| 要任意向下路径数量 | 前缀和 + 哈希表 |
| 要最大路径、直径 | 后序 DFS + 全局答案 |
| 给遍历序列建树 | 分治 + 哈希表定位 |
| 给有序数组建 BST | 二分取中点 |

---

## 七、常见坑位清单

1. **BFS 忘记判空**：`deque([None])` 后访问 `node.val` 会报错。
2. **层序遍历没有冻结层大小**：会把下一层节点混进当前层。
3. **用 `list.pop(0)` 做队列**：每次都是 $O(n)$，应使用 `deque.popleft()`。
4. **BST 只比较父子节点**：必须保证整棵左子树都小、整棵右子树都大。
5. **路径回溯忘记 `path.pop()`**：不同路径会互相污染。
6. **保存路径忘记拷贝 `path[:]`**：结果列表会被后续修改影响。
7. **最大路径和初始化为 0**：全负数用例会错。
8. **递归返回值和全局答案混淆**：直径、最大路径和最常见。
9. **构造树时 `left_size` 算错**：要用 `mid - in_l`，不是直接用 `mid`。
10. **递归太深可能爆栈**：极端斜树下 Python 默认递归深度有限，可考虑迭代或调整递归限制。

---

## 八、推荐学习顺序

1. **遍历基础**：94 中序、102 层序。
2. **简单递归**：104 最大深度、226 翻转二叉树、101 对称二叉树。
3. **后序进阶**：543 直径、124 最大路径和。
4. **BST 专题**：98 验证 BST、230 第 K 小、108 有序数组转 BST。
5. **关系题**：236 最近公共祖先。
6. **路径题**：437 路径总和 III。
7. **构造题**：105 前序 + 中序建树。

把这些题串起来看，会发现二叉树并不是很多散题，而是几套模板不断变形：

```text
DFS 递归：当前节点 + 左右子树返回值
BFS 层序：deque + popleft + 冻结层大小
BST：中序递增 / 上下界
路径：回溯 / 前缀和 / 拐点
构造：根的位置 + 左右区间递归
```

