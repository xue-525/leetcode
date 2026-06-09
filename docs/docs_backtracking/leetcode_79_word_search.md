# LeetCode 79 - 单词搜索（Word Search）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 79 |
| 难度 | 🟡 Medium |
| 标签 | 数组、字符串、回溯、矩阵、深度优先搜索 |

给定二维字符网格 `board` 和字符串 `word`，判断 `word` 是否能在网格中按"相邻单元格（上下左右）连续连接"拼出。**同一个单元格不能重复使用**。

> **核心本质**：一句话——**这是"网格上的 DFS + 回溯"**。从每个可能的起点出发，沿上下左右四个方向逐字符匹配 `word`；走过的格子临时标记为已访问（防止重复用），匹配失败就回溯（撤销标记，换方向）。本质是在隐式图（网格）上做带剪枝的路径搜索。

**示例：**
```
board = [["A","B","C","E"],
         ["S","F","C","S"],
         ["A","D","E","E"]]
word = "ABCCED"  -> true
word = "ABCB"    -> false （B 不能复用）
```

---

## 二、核心知识点突破

### 1. 从每个格子尝试当起点

`word[0]` 可能出现在网格任何位置，所以双重循环枚举所有 `(r, c)` 作为起点，对每个起点跑一次 DFS 匹配。任一起点成功即返回 True。

### 2. DFS 逐字符匹配 + 四方向扩展

定义 `dfs(r, c, k)`：表示"试图用网格 `(r,c)` 匹配 `word[k]`"。
- 若 `board[r][c] != word[k]`：不匹配，返回 False。
- 若 `k == len(word)-1`：最后一个字符也匹配上了，返回 True。
- 否则标记当前格已访问，向四个方向递归匹配 `word[k+1]`，任一成功即 True。
- 递归后**撤销标记**（回溯），以便其它路径复用该格。

### 3. 原地标记防重复访问

把走过的格子临时改成一个不会出现的字符（如 `'#'`），递归返回后改回原值。这样无需额外 `visited` 矩阵，空间最优。注意**必须在递归后恢复**，否则会污染其它起点/方向的搜索。

### 4. 剪枝优化（可选）

若 `word` 中某字符在 board 里出现次数不足，必失败可提前返回；若 `word` 末字符比首字符在 board 中更稀少，可反转 `word` 从更稀有的一端搜，减少分支。

---

## 三、简单粗暴解法（次优解 / 额外 visited 集合 + 不剪枝）

### 思路拆解

最直白的写法：用一个**额外的 `visited` 集合**记录当前路径访问过的坐标（而非原地改字符），其余逻辑相同——枚举起点，DFS 四方向匹配，命中末字符返回 True。思路清晰、不破坏输入，但多占空间。

### Python3 代码

```python
from typing import List


def exist_naive(board: List[List[str]], word: str) -> bool:
    m, n = len(board), len(board[0])

    def dfs(r: int, c: int, k: int, visited: set) -> bool:
        if board[r][c] != word[k]:        # 当前字符不匹配
            return False
        if k == len(word) - 1:            # 已匹配到最后一个字符
            return True
        visited.add((r, c))               # 标记进当前路径
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in visited:
                if dfs(nr, nc, k + 1, visited):
                    visited.discard((r, c))   # 提前成功也要保持栈整洁
                    return True
        visited.discard((r, c))           # 回溯撤销
        return False

    for r in range(m):
        for c in range(n):
            if dfs(r, c, 0, set()):
                return True
    return False
```

### 瓶颈分析

正确，但有两点不够优：

1. **额外 `visited` 集合**带来 $O(L)$ 空间（L=word 长度）和哈希查询常数；原地标记法可省掉。
2. **无任何字符频次剪枝**：即使 board 里压根没有 word 的某个字符，也会傻傻地从每个起点搜一遍。最优解可在开搜前用 `Counter` 比对字符频次、选稀有端起搜，砍掉大量无效起点。

它的优点是不修改输入、逻辑直观，适合面试快速写出第一版。

---

## 四、最优解法思路（原地标记回溯，Python3）

### 人类思考过程

1. 枚举每个格子当 `word[0]` 的起点。
2. DFS：当前格匹配 `word[k]` 吗？匹配且是最后一个 → 成功。
3. 否则把当前格改成 `'#'`（占位），四方向递归匹配 `word[k+1]`。
4. 递归结束把格子改回去（回溯）。

### 代码

```python
from typing import List


def exist(board: List[List[str]], word: str) -> bool:
    m, n = len(board), len(board[0])

    def dfs(r: int, c: int, k: int) -> bool:
        if board[r][c] != word[k]:        # 不匹配
            return False
        if k == len(word) - 1:            # 全部匹配完成
            return True
        tmp = board[r][c]
        board[r][c] = '#'                 # 原地标记已访问
        found = False
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n:
                if dfs(nr, nc, k + 1):
                    found = True
                    break
        board[r][c] = tmp                 # ★ 回溯：恢复原字符
        return found

    for r in range(m):
        for c in range(n):
            if dfs(r, c, 0):
                return True
    return False
```

### 思路小结

原地改 `'#'` 充当访问标记，省去额外集合；回溯恢复保证每条路径独立。命中末字符即层层返回 True。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(m \times n \times 3^L)$ | mn 个起点；每步除来路外有 3 个方向可走，深度 L（word 长度）。 |
| **空间** | $O(L)$ | 递归栈深度等于 word 长度；原地标记不额外占空间。 |

> **对比 visited 集合版**：原地标记省去 $O(L)$ 哈希集合，常数更小。

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **忘记回溯恢复**：递归后没把 `'#'` 改回原字符，会让该格永久不可用，导致其它路径误判失败。
2. **同格不可复用**：靠标记保证；若漏标记，`"ABCB"` 这类会错误返回 True。
3. **空 word / 空 board**：按约定处理；word 为空一般返回 True 或按题意。
4. **首字符就不匹配**：dfs 第一行 `board[r][c]!=word[k]` 直接挡掉，无需额外判断起点。
5. **word 比网格格子总数还长**：必返回 False（剪枝可提前判）。

### 🔍 面试官可能的追问（Follow-up）⭐高频

1. **「同时搜很多个单词（LeetCode 212 单词搜索 II）？」**
   → 把所有单词建成 **Trie（前缀树）**，在网格上 DFS 时沿 Trie 走，一次遍历同时匹配多个词，并用前缀剪枝。这是 Trie + 回溯的经典结合（见 `docs_graph/leetcode_208_implement_trie.md`）。

2. **「如何剪枝加速？」**
   → ① 用 `Counter` 比对 board 与 word 字符频次，缺则直接 False；② 若 word 末字符在 board 中比首字符更少，反转 word 从稀有端开搜。

3. **「允许单元格重复使用呢？」**
   → 去掉访问标记，但要防无限循环（通常加最大步数限制或转化为不同问题）。

### 🔗 关联题目

- **LeetCode 200** 岛屿数量（网格 DFS，见 `docs_graph/leetcode_200_number_of_islands.md`）
- **LeetCode 212** 单词搜索 II（Trie + 回溯）
- **LeetCode 46** 全排列（回溯模板，见 `leetcode_46_permutations.md`）
