# LeetCode 994 - 腐烂的橘子（Rotting Oranges）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 994 |
| 难度 | 🟡 Medium |
| 标签 | 广度优先搜索、矩阵、多源 BFS |

网格中 `0`=空格、`1`=新鲜橘子、`2`=腐烂橘子。每分钟，**每个**腐烂橘子会让其上下左右相邻的新鲜橘子也腐烂。返回直到没有新鲜橘子所需的**最小分钟数**；若永远无法全部腐烂，返回 `-1`。

> **核心本质**：一句话——**这是经典的"多源 BFS"求最短扩散时间**。所有初始腐烂的橘子是 BFS 的**多个起点**，同时入队，一层一层向外扩散，**BFS 的层数 = 经过的分钟数**。最后检查是否还有新鲜橘子没被波及（无法到达），有则返回 -1。

**示例：**
```
输入：grid = [[2,1,1],[1,1,0],[0,1,1]]
输出：4
```

---

## 二、核心知识点突破

### 1. 为什么是"多源"BFS

普通 BFS 从单一起点扩散；本题有**多个腐烂橘子同时**向外传染。处理办法：**把所有初始腐烂橘子一次性全部放进队列**作为第 0 层，然后一起向外 BFS。这样每一层就是"同一分钟内新腐烂的橘子"。

### 2. BFS 层数 = 时间

腐烂是按分钟同步扩散的，正好对应 BFS"逐层推进"。每处理完一整层（用 `for _ in range(len(q))` 框住），分钟数 +1。注意：若初始就没有新鲜橘子，分钟数应为 0，要小心别多加一层。

### 3. 无法全部腐烂的判定

某些新鲜橘子被空格隔离，腐烂永远到不了。做法：BFS 结束后统计**剩余新鲜橘子数**，若 >0 返回 -1。等价地：开始时记录新鲜总数 `fresh`，每腐烂一个就 `fresh -= 1`，最后看 `fresh` 是否为 0。

### 4. 多源 BFS 的通用价值

"多个起点同时扩散求最短/最晚到达时间"是高频模型：森林火灾蔓延、最近的 0/1 距离（542 题）、地图分析（1162）等都套这个框架。

---

## 三、简单粗暴解法（次优解 / 逐分钟模拟扫描）

### 思路拆解

最贴近题意的"傻"模拟：**一分钟一分钟地推进**。每一分钟，把整个网格扫一遍，找出**这一分钟之前**就腐烂的橘子（值为 2），把它们四周的新鲜橘子标记为"即将腐烂"；扫完一遍后统一把"即将腐烂"的变成 2。重复直到某一分钟没有任何新鲜橘子被腐烂为止。

### Python3 代码

```python
from copy import deepcopy
from typing import List


def oranges_rotting_sim(grid: List[List[int]]) -> int:
    m, n = len(grid), len(grid[0])
    minutes = 0
    while True:
        to_rot = []                      # 本分钟将被腐烂的新鲜橘子坐标
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 2:      # 已腐烂的去感染四周
                    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                            to_rot.append((nr, nc))
        if not to_rot:                   # 本分钟无新增腐烂 -> 结束
            break
        for r, c in to_rot:
            grid[r][c] = 2
        minutes += 1
    # 检查是否还有新鲜橘子
    if any(grid[r][c] == 1 for r in range(m) for c in range(n)):
        return -1
    return minutes
```

### 瓶颈分析

每一分钟都**完整扫描整个网格** $O(mn)$，而总分钟数最坏是 $O(mn)$ 级别，于是整体退化到 **$O((mn)^2)$**。网格一大就明显变慢。它的优点是几乎照着题意翻译、不易写错。最优的多源 BFS 让每个橘子**只被处理一次**，把时间降到 $O(mn)$。

---

## 四、最优解法思路（多源 BFS，Python3）

### 人类思考过程

1. 把所有初始腐烂橘子全塞进队列（多源），同时统计新鲜橘子数 `fresh`。
2. 一层层 BFS：每层代表过去一分钟，腐烂扩散到相邻新鲜橘子。
3. 每腐烂一个 `fresh -= 1`。处理完一层 `minutes += 1`。
4. 结束后若 `fresh == 0` 返回 `minutes`，否则 -1。

### 代码

```python
from collections import deque
from typing import List


def oranges_rotting(grid: List[List[int]]) -> int:
    m, n = len(grid), len(grid[0])
    q = deque()
    fresh = 0
    for r in range(m):
        for c in range(n):
            if grid[r][c] == 2:
                q.append((r, c))         # 所有腐烂橘子作为多源起点
            elif grid[r][c] == 1:
                fresh += 1               # 统计新鲜橘子总数

    if fresh == 0:                       # 没有新鲜橘子，0 分钟
        return 0

    minutes = 0
    while q and fresh > 0:
        minutes += 1                     # 又过了一分钟
        for _ in range(len(q)):          # 处理当前这一整层
            r, c = q.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                    grid[nr][nc] = 2     # 腐烂它，并入队下一层
                    fresh -= 1
                    q.append((nr, nc))

    return minutes if fresh == 0 else -1
```

### 思路小结

多源起点保证"同步扩散"，按层推进对应分钟数，`fresh` 计数器既驱动提前终止、又用于最终的可达性判定。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(m \times n)$ | 每个格子最多入队、出队各一次。 |
| **空间** | $O(m \times n)$ | 队列最坏容纳全部橘子。 |

> **对比暴力模拟 $O((mn)^2)$**：多源 BFS 让每个橘子只处理一次，是数量级的优化。

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **初始就没有新鲜橘子**：应返回 0，别因为进入循环多加一分钟。代码里提前 `if fresh == 0: return 0`。
2. **分钟数 off-by-one**：`minutes += 1` 要放在"处理一层之前"还是"之后"容易差一。本写法在层处理前 +1，并靠 `while q and fresh>0` 控制不多走空层。
3. **有新鲜橘子被隔离**：最后必须检查 `fresh`，否则会误返回一个分钟数而非 -1。
4. **全是空格 / 全是腐烂**：`fresh==0` 直接 0。

### 🔍 面试官可能的追问（Follow-up）

1. **「为什么不能用 DFS？」**
   → DFS 求的是"某条路径深度"，无法保证"最早到达时间"。最短扩散时间是 BFS 的强项（逐层 = 最短）。若硬用 DFS 需对每格记录最早腐烂时间并反复松弛，远不如 BFS。

2. **「如果不同腐烂源扩散速度不同（带权）？」**
   → 退化为多源 Dijkstra（优先队列按时间出队）。

3. **「求每个空格到最近腐烂橘子的距离（类似 542 矩阵 01）？」**
   → 同款多源 BFS，记录每格首次被访问时的层数即距离。

### 🔗 关联题目

- **LeetCode 200** 岛屿数量（连通块，见 `leetcode_200_number_of_islands.md`）
- **LeetCode 542** 01 矩阵（多源 BFS 求最近距离）
- **LeetCode 1162** 地图分析（多源 BFS 求最远）
- **LeetCode 286** 墙与门
