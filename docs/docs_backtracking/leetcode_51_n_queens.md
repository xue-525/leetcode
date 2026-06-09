# LeetCode 51 - N 皇后（N-Queens）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 51 |
| 难度 | 🔴 Hard |
| 标签 | 数组、回溯 |

在 `n × n` 棋盘上放置 `n` 个皇后，使它们**互不攻击**（任意两个不在同一行、同一列、同一斜线）。返回所有不同的摆法（每种用字符串棋盘表示，`Q` 为皇后、`.` 为空）。

> **核心本质**：一句话——**逐行放皇后的回溯，用三个集合 $O(1)$ 判断列与两条对角线是否被占**。每行恰好放一个皇后（行天然不冲突），只需检查"列、主对角线、副对角线"是否已有皇后。关键技巧：**同一主对角线上 `row - col` 为定值，同一副对角线上 `row + col` 为定值**，用集合记录被占用的值即可 $O(1)$ 判断。这是回溯 + 巧妙状态编码的典范。

**示例：**
```
输入：n = 4
输出：[
 [".Q..","...Q","Q...","..Q."],
 ["..Q.","Q...","...Q",".Q.."]
]
```

---

## 二、核心知识点突破

### 1. 逐行放置消除行冲突

如果"一个一个格子"地决策会有 $n^2$ 选 n 的爆炸分支。聪明做法是**一行放一个皇后**：第 `row` 行放在第几列？这样行冲突天然不存在，只剩列和对角线要查。决策树深度 = n（行数）。

### 2. 列与对角线的 $O(1)$ 判重（核心技巧）

三种攻击线，各用一个集合记录"已被占用"：
- **列**：直接记列号 `col`。
- **主对角线**（左上→右下，`↘`）：同一条线上 `row - col` 相同。
- **副对角线**（右上→左下，`↙`）：同一条线上 `row + col` 相同。

放皇后于 `(row, col)` 前，检查 `col ∉ cols and (row-col) ∉ diag1 and (row+col) ∉ diag2`。这把"扫描整行整列整斜线"的 $O(n)$ 判断降到 $O(1)$。

### 3. 回溯框架

`backtrack(row)`：若 `row == n`，所有行都放好了，记录一个解；否则枚举本行每一列 `col`，若安全则放下（更新三集合、记录位置），递归 `row+1`，再撤销。

### 4. 解的数量

N 皇后解数无简单闭式，随 n 快速增长（n=8 有 92 解）。这是 NP 风格的搜索，回溯 + 剪枝是标准解法。

---

## 三、简单粗暴解法（次优解 / 每次扫描判冲突）

### 思路拆解

不使用集合编码，**老老实实地存每行皇后所在列 `queens[row]`**，每要放一个新皇后就**遍历之前所有已放的皇后**，逐个检查是否同列或同对角线（`abs(行差) == abs(列差)` 即在对角线上）。直观、易懂、不需要想 `row±col` 的技巧。

### Python3 代码

```python
from typing import List


def solve_n_queens_naive(n: int) -> List[List[str]]:
    res: List[List[str]] = []
    queens: List[int] = []                # queens[r] = 第 r 行皇后所在列

    def is_safe(row: int, col: int) -> bool:
        for r in range(row):              # 检查之前每一行的皇后
            c = queens[r]
            if c == col:                  # 同列
                return False
            if abs(row - r) == abs(col - c):  # 同对角线（行差==列差）
                return False
        return True

    def backtrack(row: int):
        if row == n:                      # 放满 n 行
            board = []
            for c in queens:
                board.append('.' * c + 'Q' + '.' * (n - c - 1))
            res.append(board)
            return
        for col in range(n):
            if is_safe(row, col):
                queens.append(col)
                backtrack(row + 1)
                queens.pop()

    backtrack(0)
    return res
```

### 瓶颈分析

正确且省去对角线编码的思考，但 **`is_safe` 每次要遍历已放的 `row` 个皇后**，即每次判断 $O(n)$。整体在判重上多花一个 n 的因子。最优解用三个集合把判重降到 $O(1)$，对 n 较大时更快。不过对于 N 皇后这种 n 通常不大（n≤9 左右）的题，两者实际差距有限，暴力版可读性更佳。

---

## 四、最优解法思路（集合 $O(1)$ 判重，Python3）

### 人类思考过程

1. 逐行放皇后，第 `row` 行选一列。
2. 用 `cols / diag1 / diag2` 三个集合记录被占用的列、主副对角线值。
3. 选列前 $O(1)$ 查三集合都不冲突才放；放后更新集合、递归、撤销。
4. 放满 n 行就把列位置翻译成字符串棋盘记录。

### 代码

```python
from typing import List


def solve_n_queens(n: int) -> List[List[str]]:
    res: List[List[str]] = []
    queens: List[int] = []
    cols = set()                          # 被占用的列
    diag1 = set()                         # 被占用的主对角线 (row - col)
    diag2 = set()                         # 被占用的副对角线 (row + col)

    def backtrack(row: int):
        if row == n:
            res.append(['.' * c + 'Q' + '.' * (n - c - 1) for c in queens])
            return
        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue                  # 冲突，跳过
            queens.append(col)            # 放皇后
            cols.add(col); diag1.add(row - col); diag2.add(row + col)
            backtrack(row + 1)
            queens.pop()                  # 撤销
            cols.discard(col); diag1.discard(row - col); diag2.discard(row + col)

    backtrack(0)
    return res
```

### 思路小结

`row - col` 与 `row + col` 把两条对角线编码成可哈希的定值，三集合实现 $O(1)$ 冲突检测，是 N 皇后的标准最优写法。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(n!)$ 量级 | 第一行 n 种选择、第二行至多 n-1（受列冲突约束）……剪枝后远小于 $n^n$，近似 $n!$。每个解构造棋盘 $O(n^2)$。 |
| **空间** | $O(n)$ | 三个集合 + queens + 递归栈各 $O(n)$（不计结果）。 |

> **对比暴力扫描版**：集合法把每步判重从 $O(n)$ 降到 $O(1)$，但不改变搜索树规模（$O(n!)$ 级）。

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **对角线编码方向**：主对角线 `row-col`、副对角线 `row+col`，别记反或写成同一个。
2. **撤销要完整**：`queens.pop()` 和三个集合的 `discard` 都要做，漏一个就污染后续。
3. **`n = 1`**：唯一解 `[["Q"]]`。`n = 2,3` 无解，返回 `[]`。
4. **棋盘字符串构造**：第 c 列放 Q，即 `'.'*c + 'Q' + '.'*(n-c-1)`，注意长度凑齐 n。
5. **`row-col` 可能为负**：作为集合元素无妨（Python 集合支持负数），不用偏移；若用数组需 `+n` 偏移。

### 🔍 面试官可能的追问（Follow-up）⭐高频

1. **「只求解的数量，不要具体棋盘（LeetCode 52 N 皇后 II）？」**
   → 同款回溯，把记录棋盘换成计数器 +1，省去 $O(n^2)$ 的棋盘构造，更快。

2. **「能否用位运算进一步加速？」**
   → 用整数的位表示列与对角线占用，`available = ~(cols|diag1|diag2)`，取最低位试放，是竞赛级优化，常数极小。

3. **「为什么逐行放置而不是逐格？」**
   → 逐行天然消除行冲突并把决策树深度固定为 n，大幅剪枝。

### 🔗 关联题目

- **LeetCode 52** N 皇后 II（只数方案数）
- **LeetCode 37** 解数独（同类约束回溯）
- **LeetCode 46** 全排列（回溯模板，N 皇后本质是受限排列，见 `leetcode_46_permutations.md`）
