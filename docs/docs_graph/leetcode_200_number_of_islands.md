# LeetCode 200 - 岛屿数量（Number of Islands）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 200 |
| 难度 | 🟡 Medium |
| 标签 | 深度优先搜索、广度优先搜索、并查集、矩阵 |

给定一个由 `'1'`（陆地）和 `'0'`（水）组成的二维网格，计算**岛屿的数量**。岛屿被水包围，由水平或垂直相邻的陆地连接而成（不含斜对角）。

> **核心本质**：一句话——**这是"连通块计数"问题，把二维网格看成一张图，每块陆地是节点，上下左右相邻的陆地之间有边**。遍历网格，每遇到一个还没访问过的陆地 `'1'`，岛屿数 +1，然后用 **DFS/BFS"洪水填充（flood fill）"** 把与它连通的整片陆地全部标记为已访问。本质就是数"有几个连通分量"。

**示例：**
```
输入：grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
输出：3
```

---

## 二、核心知识点突破

### 1. 网格即隐式图

每个格子是一个节点，它和上、下、左、右四个方向的陆地格子有边。"岛屿"就是图论里的**连通分量（connected component）**。数岛屿 = 数连通分量个数。

### 2. 洪水填充（Flood Fill）

核心套路：外层双重循环扫描每个格子。一旦碰到值为 `'1'` 且未访问的格子，说明发现了一座**新岛屿**（计数 +1），随即从这个格子出发，把整座岛（所有连通的 `'1'`）"淹掉"——标记为已访问，避免重复计数。淹的过程用 DFS（递归/栈）或 BFS（队列）皆可。

### 3. 标记已访问的两种方式

- **原地修改**：把访问过的 `'1'` 直接改成 `'0'`（或 `'#'`），省去额外 `visited` 数组，空间最优。缺点是破坏了输入。
- **额外 `visited` 集合/矩阵**：不破坏输入，但多 $O(mn)$ 空间。

### 4. 四方向偏移技巧

用方向数组统一处理上下左右：

```python
for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
    nr, nc = r + dr, c + dc
```

避免写四遍重复代码，也便于扩展到八方向。

---

## 三、简单粗暴解法（次优解 / 并查集 Union-Find）

### 思路拆解

另一种通用思路：**并查集**。把每个陆地格子初始化为独立集合，然后遍历网格，对每个陆地格子与其右、下相邻的陆地格子做 `union` 合并。最后统计有多少个不同的"根"（连通分量数）。这是处理连通性问题的"万金油"，但对本题而言比 DFS/BFS 实现更繁琐。

### Python3 代码

```python
from typing import List


class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.count = 0                 # 连通分量数（初始由陆地数决定）

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # 路径压缩
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.parent[ra] = rb
            self.count -= 1            # 合并两块 -> 分量数减一


def num_islands_uf(grid: List[List[str]]) -> int:
    if not grid or not grid[0]:
        return 0
    m, n = len(grid), len(grid[0])
    uf = UnionFind(m * n)
    for r in range(m):
        for c in range(n):
            if grid[r][c] == '1':
                uf.count += 1          # 每块陆地先各算一个分量
    for r in range(m):
        for c in range(n):
            if grid[r][c] == '1':
                for dr, dc in ((1, 0), (0, 1)):   # 只看右、下，避免重复
                    nr, nc = r + dr, c + dc
                    if nr < m and nc < n and grid[nr][nc] == '1':
                        uf.union(r * n + c, nr * n + nc)
    return uf.count
```

### 瓶颈分析

并查集**正确且时间也接近线性**（带路径压缩 + 按秩合并近 $O(mn \cdot α)$），但对这道题来说：

1. **代码量大、易写错**（要处理二维转一维下标 `r*n+c`、路径压缩等）。
2. 相比 DFS/BFS 没有性能优势，反而常数更大。

并查集真正的用武之地是**动态加边**（如 LeetCode 305 岛屿数量 II，边来一条加一条）。对静态网格，DFS/BFS 更简洁，是首选。所以这里把它当"次优/备选"解法展示。

---

## 四、最优解法思路（DFS 洪水填充，Python3）

### 人类思考过程

1. 扫描每个格子，遇到没淹过的陆地 → 新岛屿，计数 +1。
2. 立刻从它出发把整座岛淹掉（标记访问），这样后面扫到同岛的格子不会重复计数。
3. 淹的方式：递归向四个方向扩散。

### 代码

```python
from typing import List


def num_islands(grid: List[List[str]]) -> int:
    if not grid or not grid[0]:
        return 0
    m, n = len(grid), len(grid[0])
    count = 0

    def dfs(r: int, c: int) -> None:
        # 越界或遇到水/已访问，停止
        if r < 0 or r >= m or c < 0 or c >= n or grid[r][c] != '1':
            return
        grid[r][c] = '0'               # 淹掉当前格（标记已访问）
        dfs(r + 1, c)                  # 向四个方向扩散
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    for r in range(m):
        for c in range(n):
            if grid[r][c] == '1':      # 发现新岛屿
                count += 1
                dfs(r, c)              # 淹掉整座岛
    return count
```

### BFS 版本（避免深递归栈溢出）

```python
from collections import deque


def num_islands_bfs(grid: List[List[str]]) -> int:
    if not grid or not grid[0]:
        return 0
    m, n = len(grid), len(grid[0])
    count = 0
    for r in range(m):
        for c in range(n):
            if grid[r][c] == '1':
                count += 1
                q = deque([(r, c)])
                grid[r][c] = '0'
                while q:
                    x, y = q.popleft()
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == '1':
                            grid[nx][ny] = '0'   # 入队即标记，防重复入队
                            q.append((nx, ny))
    return count
```

### 思路小结

DFS/BFS 把"一座岛"一次性淹完，确保每座岛只被计数一次。原地改 `'1'→'0'` 充当 `visited`，省额外空间。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(m \times n)$ | 每个格子最多被访问常数次（外层扫描 + 一次淹没）。 |
| **空间** | DFS $O(m \times n)$ / BFS $O(\min(m,n))$ | DFS 递归栈最坏（全是陆地的蛇形）达 $O(mn)$；BFS 队列最坏为较短边的量级。原地标记不额外占空间。 |

> **BFS 优势**：网格很大且陆地连成一片时，DFS 递归可能栈溢出，BFS 用显式队列更安全。

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **空网格 / 空行**：先判 `not grid or not grid[0]` 返回 0。
2. **字符 vs 整数**：网格里是字符串 `'1'/'0'`，比较时别写成整数 `1/0`。
3. **DFS 栈溢出**：超大网格（如 300×300 全陆地）递归可能超 Python 默认递归深度，改用 BFS 或显式栈。
4. **只能四方向**：本题不含对角线相邻，别误加八方向。
5. **修改输入的副作用**：若题目不允许改输入，需用额外 `visited` 集合。

### 🔍 面试官可能的追问（Follow-up）

1. **「如果允许对角线相邻？」**
   → 方向数组扩展为 8 个偏移。

2. **「动态添加陆地，每次返回当前岛屿数（LeetCode 305 岛屿数量 II）？」**
   → 此时并查集是最佳解：每加一块陆地，与已有相邻陆地 union，实时维护分量数。这正是并查集胜过 DFS 的场景。

3. **「求最大岛屿面积（LeetCode 695）？」**
   → DFS 返回每座岛的格子数，取最大。

### 🔗 关联题目

- **LeetCode 994** 腐烂的橘子（多源 BFS，见 `leetcode_994_rotting_oranges.md`）
- **LeetCode 695** 岛屿的最大面积
- **LeetCode 305** 岛屿数量 II（并查集动态加点）
- **LeetCode 130** 被围绕的区域（边界 flood fill）
