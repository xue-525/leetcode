# LeetCode 207 - 课程表（Course Schedule）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 207 |
| 难度 | 🟡 Medium |
| 标签 | 深度优先搜索、广度优先搜索、图、拓扑排序 |

共 `numCourses` 门课（编号 `0` 到 `numCourses-1`）。`prerequisites[i] = [a, b]` 表示"学 `a` 前必须先学 `b`"。判断是否**能修完所有课程**（返回 `True`/`False`）。

> **核心本质**：一句话——**这是判断有向图中是否存在环**。把课程看成节点、先修关系 `b → a`（先学 b 才能学 a）看成有向边，能修完所有课 ⟺ 这张图**无环**（是 DAG），即存在**拓扑排序**。两种标准武器：① **BFS 拓扑排序（Kahn 算法）**——反复移除入度为 0 的节点，若能移除全部则无环；② **DFS 三色标记**——递归检测后向边（环）。

**示例：**
```
输入：numCourses = 2, prerequisites = [[1, 0]]
输出：true     （先学 0 再学 1，可行）
输入：numCourses = 2, prerequisites = [[1, 0], [0, 1]]
输出：false    （0 和 1 互相依赖，成环）
```

---

## 二、核心知识点突破

### 1. 建图：方向是关键

`[a, b]` = "学 a 前要先学 b"。建有向边 `b → a`（"b 是 a 的前提，学完 b 才能解锁 a"）。方向搞反会导致拓扑排序完全错误。

### 2. 拓扑排序与环

**拓扑排序**：把 DAG 的节点排成线性序列，使每条边都从前指向后。**当且仅当图无环时存在拓扑排序**。所以"能否修完所有课" = "图是否无环" = "是否存在拓扑排序"。

### 3. Kahn 算法（BFS 拓扑排序）

- 计算每个节点的**入度**（指向它的边数）。
- 把所有入度为 0 的节点入队（无前提，可立即学）。
- 反复：出队一个节点（学它），把它指向的邻居入度 -1；某邻居入度降为 0 就入队。
- 统计共学了多少门。若 == `numCourses`，无环可行；否则有环（剩下的节点入度永远 >0，卡在环里）。

### 4. DFS 三色标记

每个节点三种状态：`0` 未访问、`1` 访问中（在当前递归栈里）、`2` 已完成。DFS 时若遇到状态为 `1` 的邻居，说明回到了"正在访问"的祖先 → **存在环**。访问完置 `2`。

---

## 三、简单粗暴解法（次优解 / DFS 反复检测，无记忆化）

### 思路拆解

最朴素的判环想法：对每个节点跑一次 DFS，沿先修边往下走，用一个"当前路径集合 `path`"记录递归栈上的节点；如果走到一个已经在 `path` 里的节点，就说明绕回来了 = 有环。**不做记忆化**，每个起点都独立重新搜。

### Python3 代码

```python
from collections import defaultdict
from typing import List


def can_finish_naive(numCourses: int, prerequisites: List[List[int]]) -> bool:
    graph = defaultdict(list)
    for a, b in prerequisites:
        graph[b].append(a)               # 边 b -> a

    def has_cycle(node, path) -> bool:
        if node in path:                 # 回到递归栈中的节点 -> 环
            return True
        path.add(node)
        for nxt in graph[node]:
            if has_cycle(nxt, path):
                return True
        path.remove(node)                # 回溯，离开当前路径
        return False

    for start in range(numCourses):
        if has_cycle(start, set()):      # 每个起点独立搜（无记忆化）
            return False
    return True
```

### 瓶颈分析

没有记忆化，**同一个节点会被不同起点反复重新探索**，最坏达到指数级 / 高多项式开销，对稠密依赖图会非常慢甚至 TLE。它的好处是逻辑直白、便于理解"环 = 回到路径上的点"。最优解（DFS 三色或 Kahn）让**每个节点和每条边只处理一次**，降到 $O(V+E)$。

---

## 四、最优解法思路（Python3）

### 解法 A：Kahn 算法（BFS 拓扑排序，推荐）

#### 人类思考过程
1. 入度为 0 的课没有前提，先学它们。
2. 学完一门，就把它"解锁"的后续课的入度减一；谁的入度归零就能学了，入队。
3. 数能学的总数，等于总课数就说明无环。

```python
from collections import defaultdict, deque
from typing import List


def can_finish(numCourses: int, prerequisites: List[List[int]]) -> bool:
    graph = defaultdict(list)
    indegree = [0] * numCourses
    for a, b in prerequisites:
        graph[b].append(a)               # b -> a
        indegree[a] += 1                 # a 的入度 +1

    q = deque([i for i in range(numCourses) if indegree[i] == 0])
    learned = 0
    while q:
        node = q.popleft()
        learned += 1                     # 学完一门
        for nxt in graph[node]:
            indegree[nxt] -= 1           # 解锁后继
            if indegree[nxt] == 0:
                q.append(nxt)
    return learned == numCourses         # 全学完 = 无环
```

### 解法 B：DFS 三色标记

```python
from collections import defaultdict
from typing import List


def can_finish_dfs(numCourses: int, prerequisites: List[List[int]]) -> bool:
    graph = defaultdict(list)
    for a, b in prerequisites:
        graph[b].append(a)
    state = [0] * numCourses             # 0=未访问 1=访问中 2=完成

    def dfs(node) -> bool:               # 返回 True 表示无环
        if state[node] == 1:             # 遇到"访问中" -> 有环
            return False
        if state[node] == 2:             # 已确认安全
            return True
        state[node] = 1                  # 标记访问中
        for nxt in graph[node]:
            if not dfs(nxt):
                return False
        state[node] = 2                  # 完成
        return True

    return all(dfs(i) for i in range(numCourses))
```

### 思路小结

Kahn 用"入度归零"逐步剥离 DAG，剥不完就有环；DFS 用三色识别"回到递归栈中节点"的后向边。两者都 $O(V+E)$，且通过状态记忆避免重复访问。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(V + E)$ | V=课程数，E=先修关系数。建图、每个节点和每条边各处理一次。 |
| **空间** | $O(V + E)$ | 邻接表 $O(E)$ + 入度数组/状态数组/队列 $O(V)$。 |

> **对比无记忆暴力**：记忆化（入度或三色状态）把重复探索压成一次，是从指数到线性的关键。

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **建边方向反了**：`[a,b]` 是 `b → a`。反向会让答案完全错误，务必想清"谁先谁后"。
2. **没有先修关系**：`prerequisites` 为空时所有课入度 0，直接全可学，返回 True。
3. **自环 `[a,a]`**：a 依赖自己，必为环 → False。Kahn 中 a 入度恒 ≥1 永不入队，自然判 false。
4. **孤立节点**：没有任何边的课入度 0，正常被学。
5. **DFS 栈溢出**：链很长时递归深，可改 Kahn（迭代）。

### 🔍 面试官可能的追问（Follow-up）⭐高频

1. **「要求返回一个可行的修课顺序（LeetCode 210 课程表 II）？」**
   → Kahn 算法出队顺序就是一个拓扑序，把出队节点依次记录即可；若最终长度 < numCourses 说明有环返回空。

2. **「Kahn 和 DFS 怎么选？」**
   → 要输出拓扑序用 Kahn 最自然；只判环、或图深而稀疏用 DFS 也可。Kahn 是迭代无栈溢出风险。

3. **「如何找出环上的具体课程？」**
   → DFS 三色法中，处于状态 1 的节点构成的递归栈即环的一部分。

### 🔗 关联题目

- **LeetCode 210** 课程表 II（输出拓扑序）
- **LeetCode 269** 火星词典（拓扑排序应用）
- **LeetCode 802** 找到最终的安全状态
