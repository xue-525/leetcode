# LeetCode 73 - 矩阵置零（Set Matrix Zeroes）

## 题目描述

给定一个 `m × n` 的整数矩阵，如果某个元素为 `0`，则将其所在的整行和整列都置为 `0`。
要求**原地修改**，不能使用额外的矩阵副本。

**示例：**
```
输入：
[[1, 1, 1],
 [1, 0, 1],
 [1, 1, 1]]

输出：
[[1, 0, 1],
 [0, 0, 0],
 [1, 0, 1]]
```

```
输入：
[[0, 1, 2, 0],
 [3, 4, 5, 2],
 [1, 3, 1, 5]]

输出：
[[0, 0, 0, 0],
 [0, 4, 5, 0],
 [0, 3, 1, 0]]
```

---

## 核心难点

**不能边扫描边置零。** 如果发现一个 0 就立刻把那行那列都清零，后续扫描到的新 0 无法判断是原本就有的，还是刚刚被置入的，会导致错误扩散。

**正确思路：两次遍历。**
1. 第一次遍历：只**记录**哪些行、哪些列含有原始的 0
2. 第二次遍历：根据记录，统一置零

---

## 方法一：额外空间记录行列（O(m+n) 空间）

### 思路

用两个集合分别记录含 0 的行号和列号，然后遍历矩阵置零。

### 代码

```python
class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        m, n = len(matrix), len(matrix[0])
        zero_rows = set()
        zero_cols = set()

        # 第一次遍历：记录所有含 0 的行和列
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    zero_rows.add(i)
                    zero_cols.add(j)

        # 第二次遍历：统一置零
        for i in range(m):
            for j in range(n):
                if i in zero_rows or j in zero_cols:
                    matrix[i][j] = 0


# 测试
matrix = [[1, 1, 1],
          [1, 0, 1],
          [1, 1, 1]]
Solution().setZeroes(matrix)
print(matrix)   # [[1,0,1],[0,0,0],[1,0,1]]
```

### 复杂度

| 项目 | 结果 |
|------|------|
| 时间复杂度 | O(m × n) |
| 空间复杂度 | O(m + n)，两个集合各最多存 m 和 n 个元素 |

---

## 方法二：原地标记（O(1) 空间）——最优解

### 核心思想

不用额外集合，直接把"第几行/列需要置零"的信息**写在矩阵自身的第一行和第一列**里，把它们当作标记数组使用。

```
matrix[0][j] = 0  →  第 j 列需要置零
matrix[i][0] = 0  →  第 i 行需要置零
```

但第一行和第一列本身也可能需要置零，用两个布尔变量单独记录。

### 执行步骤

```
Step 1：检查第一行、第一列自身是否含 0，记录到布尔变量
Step 2：遍历矩阵内部（跳过第 0 行和第 0 列），
        若 matrix[i][j] == 0，
        则将 matrix[i][0] 和 matrix[0][j] 置 0 作为标记
Step 3：根据第一行、第一列的标记，对内部元素（跳过第 0 行和第 0 列）置零
Step 4：根据 Step 1 的布尔变量，单独处理第一行和第一列
```

**顺序很关键：** Step 3 必须先于 Step 4，否则第一行/列的标记信息会被提前覆盖。

### 图示

```
原始矩阵（* 表示原始 0 的位置）：

      col0  col1  col2  col3
row0 [  1     1     1     1  ]
row1 [  1     0*    1     1  ]   ← matrix[1][1] = 0
row2 [  1     1     1     1  ]

Step 2 后（用第一行、第一列做标记）：

      col0  col1  col2  col3
row0 [  1     0  ← 1     1  ]   ← matrix[0][1] 被标记为 0
row1 [  0  ←  0*    1     1  ]  ← matrix[1][0] 被标记为 0
row2 [  1     1     1     1  ]

Step 3 后（根据标记，处理内部元素）：

      col0  col1  col2  col3
row0 [  1     0     1     1  ]
row1 [  0     0     0     0  ]   ← row1 整行置零（matrix[1][0]=0）
row2 [  1     0     1     1  ]   ← col1 整列置零（matrix[0][1]=0）
```

### 代码

```python
class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        m, n = len(matrix), len(matrix[0])

        # Step 1：记录第一行、第一列自身是否含 0
        first_row_has_zero = any(matrix[0][j] == 0 for j in range(n))
        first_col_has_zero = any(matrix[i][0] == 0 for i in range(m))

        # Step 2：用第一行、第一列标记内部元素（从 i=1, j=1 开始）
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0    # 标记第 i 行
                    matrix[0][j] = 0    # 标记第 j 列

        # Step 3：根据标记，将内部元素置零
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0

        # Step 4：单独处理第一行和第一列（根据 Step 1 的布尔变量）
        if first_row_has_zero:
            for j in range(n):
                matrix[0][j] = 0

        if first_col_has_zero:
            for i in range(m):
                matrix[i][0] = 0


# 测试
matrix1 = [[1, 1, 1],
           [1, 0, 1],
           [1, 1, 1]]
Solution().setZeroes(matrix1)
print(matrix1)  # [[1,0,1],[0,0,0],[1,0,1]]

matrix2 = [[0, 1, 2, 0],
           [3, 4, 5, 2],
           [1, 3, 1, 5]]
Solution().setZeroes(matrix2)
print(matrix2)  # [[0,0,0,0],[0,4,5,0],[0,3,1,0]]
```

### 复杂度

| 项目 | 结果 |
|------|------|
| 时间复杂度 | O(m × n) |
| 空间复杂度 | O(1)，只用了两个布尔变量 |

---

## 执行过程逐步示意（方法二）

以 `matrix2` 为例：

```
输入：
[[0, 1, 2, 0],
 [3, 4, 5, 2],
 [1, 3, 1, 5]]

Step 1：
  first_row_has_zero = True  （matrix[0][0]=0，matrix[0][3]=0）
  first_col_has_zero = True  （matrix[0][0]=0）

Step 2：遍历内部（i>=1, j>=1），无内部 0，标记不变

Step 3：内部元素根据标记置零（此时第一行全为原始值，无内部标记触发）
  矩阵不变

Step 4：
  first_row_has_zero=True → 第 0 行全置 0 → [0,0,0,0]
  first_col_has_zero=True → 第 0 列全置 0 → col0 全为 0

最终：
[[0, 0, 0, 0],
 [0, 4, 5, 0],
 [0, 3, 1, 0]]
```

---

## 两种方法对比

| 对比项 | 方法一（集合） | 方法二（原地标记） |
|--------|--------------|-----------------|
| 时间复杂度 | O(m × n) | O(m × n) |
| 空间复杂度 | O(m + n) | O(1) |
| 代码复杂度 | 简单直观 | 需要注意处理顺序 |
| 推荐场景 | 理解思路、快速实现 | 面试最优解 |

---

## 知识点总结

### 1. 二维列表的结构与索引

#### 二维列表是什么

Python 中的二维列表就是**列表的列表**，可以理解为一张表格，有行和列：

```python
matrix = [
    [1, 2, 3],   # 第 0 行
    [4, 5, 6],   # 第 1 行
    [7, 8, 9],   # 第 2 行
]
```

在内存中，`matrix` 是一个包含 3 个元素的列表，每个元素本身也是一个列表（即一行）。

#### `matrix[i]` 和 `matrix[i][j]`

```python
matrix[0]      # 取第 0 行 → [1, 2, 3]
matrix[1]      # 取第 1 行 → [4, 5, 6]

matrix[0][2]   # 取第 0 行第 2 列 → 3
matrix[1][1]   # 取第 1 行第 1 列 → 5
```

`matrix[i][j]` 等价于先取第 `i` 行（得到一个列表），再取该列表的第 `j` 个元素。

#### `m, n = len(matrix), len(matrix[0])` 逐步拆解

```python
matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
]

len(matrix)     # 3 → 有多少行（最外层列表的长度）
len(matrix[0])  # 4 → 有多少列（第 0 行的长度）

m, n = len(matrix), len(matrix[0])
# m = 3（行数），n = 4（列数）
```

这是处理二维矩阵题目的**标准写法**，几乎每道矩阵题都会用到。

`matrix[0]` 取第一行，其长度就等于列数（前提是矩阵每行等长，即合法的矩形矩阵）。

#### 遍历整个矩阵的标准写法

```python
for i in range(m):        # i 遍历行下标 0 ~ m-1
    for j in range(n):    # j 遍历列下标 0 ~ n-1
        print(matrix[i][j])
```

---

### 2. 原地标记（In-place Flagging）

当题目要求 O(1) 额外空间时，常见技巧是**借用输入矩阵本身的某一部分作为标记区**。

本题借用第一行和第一列，但需要注意：
- 标记区自身的原始状态必须提前保存（本题用布尔变量）
- 内部元素的处理必须在标记区被覆盖之前完成

### 2. 两次遍历的必要性

```
错误思路（边扫描边置零）：
  发现 matrix[1][1]=0 → 立刻把第1行第1列清零
  → 后续扫描到的 0 无法判断是原有的还是新置入的

正确思路（先记录，再置零）：
  第一次遍历只记录，第二次遍历才修改
  → 保证只有原始 0 影响结果
```

### 3. 处理顺序的重要性（方法二）

```
必须先处理内部元素（Step 3），再处理第一行列（Step 4）。

若先处理第一行列：
  第一行被置零后，Step 3 中所有列都会被错误触发置零。
```

### 4. 相关题目

| 题目 | 关联点 |
|------|--------|
| LeetCode 73（本题） | 矩阵置零 |
| LeetCode 48 | 旋转矩阵（原地修改矩阵） |
| LeetCode 54 | 螺旋矩阵（矩阵遍历） |
| LeetCode 74 | 搜索二维矩阵 |
| LeetCode 240 | 搜索二维矩阵 II |
