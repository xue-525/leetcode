# LeetCode 54 - 螺旋矩阵（Spiral Matrix）

## 题目描述

给你一个 `m × n` 的矩阵，请按照**顺时针螺旋顺序**，返回矩阵中的所有元素。

**示例 1：**
```
输入：
[[1, 2, 3],
 [4, 5, 6],
 [7, 8, 9]]

输出：[1, 2, 3, 6, 9, 8, 7, 4, 5]
```

**示例 2：**
```
输入：
[[ 1,  2,  3,  4],
 [ 5,  6,  7,  8],
 [ 9, 10, 11, 12]]

输出：[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
```

**顺时针螺旋路径图示（3×3）：**
```
→ → →
      ↓
← ← ↓
↑       
↑ → ↓  ← 中心
```
实际路径：
```
1 → 2 → 3
            ↓
4   5   6
↑           ↓
7 ← 8 ← 9
然后：5（中心）
```

---

## 方法一：边界收缩法（推荐）

### 核心思想

用四条边界线 `top`、`bottom`、`left`、`right` 围住当前还未遍历的区域。
每走完一条边，就将对应边界向内收缩一格，直到边界交叉为止。

```
初始：
top    = 0          （最上面一行的索引）
bottom = m - 1      （最下面一行的索引）
left   = 0          （最左边一列的索引）
right  = n - 1      （最右边一列的索引）
```

**四个方向的遍历顺序（每轮循环）：**

```
① 从左到右：遍历第 top 行，[left .. right]，完成后 top += 1
② 从上到下：遍历第 right 列，[top .. bottom]，完成后 right -= 1
③ 从右到左：遍历第 bottom 行，[right .. left]，完成后 bottom -= 1（需检查 top <= bottom）
④ 从下到上：遍历第 left 列，[bottom .. top]，完成后 left += 1（需检查 left <= right）
```

**为什么③④需要额外检查？**

走完①②后，`top` 和 `right` 都已收缩。
若矩阵只剩单行或单列，③④方向其实已经没有元素可走，若不检查会导致重复收录元素。

### 代码

```python
class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        m, n = len(matrix), len(matrix[0])
        top, bottom, left, right = 0, m - 1, 0, n - 1
        result = []

        while top <= bottom and left <= right:
            # ① 从左到右，遍历上边界这一行
            for j in range(left, right + 1):
                result.append(matrix[top][j])
            top += 1

            # ② 从上到下，遍历右边界这一列
            for i in range(top, bottom + 1):
                result.append(matrix[i][right])
            right -= 1

            # ③ 从右到左，遍历下边界这一行（需确认还有行剩余）
            if top <= bottom:
                for j in range(right, left - 1, -1):
                    result.append(matrix[bottom][j])
                bottom -= 1

            # ④ 从下到上，遍历左边界这一列（需确认还有列剩余）
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    result.append(matrix[i][left])
                left += 1

        return result


# 测试
matrix1 = [[1, 2, 3],
           [4, 5, 6],
           [7, 8, 9]]
print(Solution().spiralOrder(matrix1))
# [1, 2, 3, 6, 9, 8, 7, 4, 5]

matrix2 = [[ 1,  2,  3,  4],
           [ 5,  6,  7,  8],
           [ 9, 10, 11, 12]]
print(Solution().spiralOrder(matrix2))
# [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
```

---

## 执行过程逐步示意（3×3 矩阵）

```
初始矩阵：
[1, 2, 3]
[4, 5, 6]
[7, 8, 9]

top=0, bottom=2, left=0, right=2

=== 第 1 轮 ===
① 左→右（top=0行）：收集 1, 2, 3        top → 1
② 上→下（right=2列）：收集 6, 9         right → 1
③ top(1)<=bottom(2)，右→左（bottom=2行）：收集 8, 7    bottom → 1
④ left(0)<=right(1)，下→上（left=0列）：收集 4         left → 1

result = [1, 2, 3, 6, 9, 8, 7, 4]
当前边界：top=1, bottom=1, left=1, right=1

=== 第 2 轮 ===
① 左→右（top=1行）：收集 5              top → 2
② 上→下（right=1列，top=2>bottom=1）：无元素    right → 0
③ top(2) > bottom(1)，跳过
④ left(1) > right(0)，跳过

result = [1, 2, 3, 6, 9, 8, 7, 4, 5]

=== 循环结束（top=2 > bottom=1）===
```

---

## 方法二：方向数组法

### 思想

用一个方向向量数组表示右、下、左、上四个方向，按顺序循环切换。
当下一步越界或已访问时，顺时针换到下一个方向继续走。

```python
class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        m, n = len(matrix), len(matrix[0])
        visited = [[False] * n for _ in range(m)]
        result = []

        # 方向：右、下、左、上
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        d = 0       # 当前方向索引
        r, c = 0, 0 # 当前位置

        for _ in range(m * n):
            result.append(matrix[r][c])
            visited[r][c] = True

            # 计算下一步位置
            nr, nc = r + directions[d][0], c + directions[d][1]

            # 若下一步越界或已访问，顺时针换方向
            if not (0 <= nr < m and 0 <= nc < n) or visited[nr][nc]:
                d = (d + 1) % 4
                nr, nc = r + directions[d][0], c + directions[d][1]

            r, c = nr, nc

        return result


# 测试
matrix1 = [[1, 2, 3],
           [4, 5, 6],
           [7, 8, 9]]
print(Solution().spiralOrder(matrix1))
# [1, 2, 3, 6, 9, 8, 7, 4, 5]
```

---

## 两种方法对比

| 对比项 | 边界收缩法 | 方向数组法 |
|--------|-----------|-----------|
| 时间复杂度 | O(m × n) | O(m × n) |
| 空间复杂度 | O(1)（不含输出） | O(m × n)（visited 数组） |
| 代码直观性 | 边界清晰，逻辑分段 | 模拟行走，扩展性强 |
| 易错点 | ③④步需额外检查 | 换向条件需精确 |
| 推荐程度 | 面试首选 | 适合变体题目 |

---

## 知识点总结

### 1. 边界收缩模式

矩阵的"层层剥开"问题通用套路：

```python
top, bottom, left, right = 0, m-1, 0, n-1

while top <= bottom and left <= right:
    # 处理当前最外层
    ...
    # 收缩边界，进入下一层
    top += 1
    bottom -= 1
    left += 1
    right -= 1
```

常见应用：螺旋矩阵、顺时针打印矩阵、矩阵旋转。

### 2. 方向数组技巧

用方向数组统一管理上下左右四个方向，避免写四个 `if` 分支：

```python
# 顺时针：右、下、左、上
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

# 下一步坐标
nr = r + directions[d][0]
nc = c + directions[d][1]

# 顺时针切换方向
d = (d + 1) % 4
```

此技巧广泛应用于：BFS/DFS 网格遍历、迷宫问题、岛屿问题。

#### 方向坐标如何推导

矩阵用 `matrix[i][j]` 访问，`i` 是行号、`j` 是列号：

```
        j=0  j=1  j=2
i=0  [  1    2    3  ]
i=1  [  4    5    6  ]
i=2  [  7    8    9  ]
```

**行号向下增大，列号向右增大。** 从当前位置 `(i, j)` 移动一步：

```
向右：列+1，行不变  →  (i+0,  j+1)  →  ( 0, +1)
向左：列-1，行不变  →  (i+0,  j-1)  →  ( 0, -1)
向下：行+1，列不变  →  (i+1,  j+0)  →  (+1,  0)
向上：行-1，列不变  →  (i-1,  j+0)  →  (-1,  0)
```

所以四个方向坐标为：

```python
directions = [
    ( 0, +1),   # 右：列+1
    (+1,  0),   # 下：行+1
    ( 0, -1),   # 左：列-1
    (-1,  0),   # 上：行-1
]
```

#### 为什么"下"是 `(1, 0)` 而不是 `(0, -1)`

矩阵坐标系与数学 XY 坐标系的 **y 轴方向相反**：

| | 数学 XY 坐标系 | 矩阵坐标系 |
|---|---|---|
| 横方向 | x 向右增大 | j（列）向右增大 |
| 纵方向 | y **向上**增大 | i（行）**向下**增大 |
| "向下"操作 | y - 1 | i + 1 |

矩阵从左上角出发，`i=0` 在最上面，`i` 越大越靠下，所以向下走就是 `i+1`，即 `(1, 0)`。

> 记住：**矩阵行号向下增大**，这是与数学坐标系最大的区别。

### 3. 单行 / 单列矩阵的边界情况

```python
# 单行矩阵：[[1, 2, 3, 4]]
# 走完①后 top=1 > bottom=0，③④会被跳过，不会重复收集

# 单列矩阵：[[1], [2], [3]]
# 走完①②后 right=-1 < left=0，③④会被跳过
```

边界收缩法中的 `if top <= bottom` 和 `if left <= right` 正是为了处理这两种退化情况。

### 4. `range` 倒序写法

```python
# 从右到左（j 从 right 到 left）
for j in range(right, left - 1, -1):
    ...

# 从下到上（i 从 bottom 到 top）
for i in range(bottom, top - 1, -1):
    ...
```

`range(start, stop, -1)` 的 stop 是**开区间**，所以要写 `left - 1` 和 `top - 1` 才能包含 `left` 和 `top`。

### 5. 相关题目

| 题目 | 变化点 |
|------|--------|
| LeetCode 54（本题） | 读取螺旋顺序 |
| LeetCode 59 | 螺旋矩阵 II（按螺旋顺序填入数字，反向操作） |
| LeetCode 48 | 旋转图像（矩阵原地旋转 90°） |
| LeetCode 73 | 矩阵置零 |
| LeetCode 885 | 螺旋矩阵 III（从任意位置出发的螺旋） |
