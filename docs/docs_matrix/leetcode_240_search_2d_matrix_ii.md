# LeetCode 240 - 搜索二维矩阵 II（Search a 2D Matrix II）

## 题目描述

编写一个高效的算法来搜索 `m × n` 矩阵 `matrix` 中的一个目标值 `target`。该矩阵具有以下特性：

- 每行的元素从左到右**升序排列**
- 每列的元素从上到下**升序排列**

**示例 1：**
```
matrix = [
  [ 1,  4,  7, 11, 15],
  [ 2,  5,  8, 12, 19],
  [ 3,  6,  9, 16, 22],
  [10, 13, 14, 17, 24],
  [18, 21, 23, 26, 30]
]
target = 5  →  返回 True
target = 20 →  返回 False
```

**示例 2：**
```
matrix = [[1, 1]]
target = 2  →  返回 False
```

---

## 方法一：Z 形查找（右上角出发，推荐）

### 核心思想

选择**右上角**作为起点（也可以从左下角出发，道理相同）。  
右上角这个位置非常特殊：

```
           ← 向左走，值变小
matrix[r][c]
           ↓ 向下走，值变大
```

因此，每次比较后可以**排除整行或整列**，每步都能缩小搜索范围：

| 当前值与 target 的关系 | 操作 | 原因 |
|---|---|---|
| `matrix[r][c] == target` | 找到，返回 True | — |
| `matrix[r][c] > target` | `c -= 1`（向左移） | 当前列所有元素 ≥ `matrix[r][c]` > target，整列排除 |
| `matrix[r][c] < target` | `r += 1`（向下移） | 当前行所有元素 ≤ `matrix[r][c]` < target，整行排除 |

### 图示（查找 target = 5）

```
起点 → matrix[0][4] = 15 > 5，向左
       matrix[0][3] = 11 > 5，向左
       matrix[0][2] =  7 > 5，向左
       matrix[0][1] =  4 < 5，向下
       matrix[1][1] =  5 == 5，找到！
```

走了 5 步，而暴力法需要遍历 25 个元素。

### 代码

```python
from typing import List

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False

        m, n = len(matrix), len(matrix[0])
        r, c = 0, n - 1  # 从右上角出发

        while r < m and c >= 0:
            if matrix[r][c] == target:
                return True
            elif matrix[r][c] > target:
                c -= 1  # 当前值太大，向左排除一列
            else:
                r += 1  # 当前值太小，向下排除一行

        return False


# 测试
matrix = [
    [ 1,  4,  7, 11, 15],
    [ 2,  5,  8, 12, 19],
    [ 3,  6,  9, 16, 22],
    [10, 13, 14, 17, 24],
    [18, 21, 23, 26, 30]
]
print(Solution().searchMatrix(matrix, 5))   # True
print(Solution().searchMatrix(matrix, 20))  # False
```

**复杂度：**

| | 复杂度 |
|---|---|
| 时间 | O(m + n)，最多走 m + n 步 |
| 空间 | O(1) |

---

## 为什么选右上角（或左下角）

矩阵中任意一个位置，其四个方向的大小关系是：

```
         更小 ←  当前  → 更大
                   ↕
              上小 / 下大
```

只有**右上角**和**左下角**满足"一个方向变大，另一个方向变小"的性质，  
使得每一步都能精确地**排除一行或一列**，不会遗漏。

**为什么不能用左上角或右下角？**

- 左上角：向右和向下都是更大，无法判断该去哪个方向
- 右下角：向左和向上都是更小，同样无法唯一确定方向

---

## 方法二：逐行二分查找

### 思想

由于每一行都是有序的，可以对每一行单独做二分查找。

```python
import bisect
from typing import List

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for row in matrix:
            pos = bisect.bisect_left(row, target)
            if pos < len(row) and row[pos] == target:
                return True
        return False


# 测试
matrix = [
    [ 1,  4,  7, 11, 15],
    [ 2,  5,  8, 12, 19],
    [ 3,  6,  9, 16, 22],
    [10, 13, 14, 17, 24],
    [18, 21, 23, 26, 30]
]
print(Solution().searchMatrix(matrix, 5))   # True
print(Solution().searchMatrix(matrix, 20))  # False
```

**复杂度：**

| | 复杂度 |
|---|---|
| 时间 | O(m log n)，对 m 行各做一次二分 |
| 空间 | O(1) |

---

## 两种方法对比

| 对比项 | Z 形查找 | 逐行二分 |
|---|---|---|
| 时间复杂度 | **O(m + n)** | O(m log n) |
| 空间复杂度 | O(1) | O(1) |
| 利用的性质 | 行列均有序 | 仅利用行有序 |
| 代码简洁度 | 极简 | 略繁（需处理边界） |
| 面试推荐 | **首选** | 备选 |

当 m 和 n 相近时，Z 形查找的 O(m + n) 远优于 O(m log n)。  
例如 1000×1000 矩阵：O(m + n) ≈ 2000 步，O(m log n) ≈ 10000 步。

---

## 执行过程逐步示意（查找 target = 14）

```
matrix（5×5）：
 1   4   7  11  15
 2   5   8  12  19
 3   6   9  16  22
10  13  14  17  24
18  21  23  26  30

起点：r=0, c=4

步骤 1：matrix[0][4]=15 > 14 → c=3
步骤 2：matrix[0][3]=11 < 14 → r=1
步骤 3：matrix[1][3]=12 < 14 → r=2
步骤 4：matrix[2][3]=16 > 14 → c=2
步骤 5：matrix[3][2]=14 == 14 → 返回 True ✓

共 5 步，而 5×5=25 个元素用暴力法最坏需要 25 步。
```

---

## 知识点总结

### 1. Z 形查找（Staircase Search）

这是一种专门利用"行列均有序"矩阵的经典技巧：

```python
r, c = 0, n - 1  # 右上角出发

while r < m and c >= 0:
    if matrix[r][c] == target:
        return True
    elif matrix[r][c] > target:
        c -= 1  # 排除整列
    else:
        r += 1  # 排除整行
```

**关键点**：每步排除一整行或一整列，总步数不超过 m + n。

### 2. 二分查找与 `bisect` 模块

Python 内置 `bisect` 模块可直接对有序列表做二分：

```python
import bisect

arr = [1, 3, 5, 7, 9]

bisect.bisect_left(arr, 5)   # 返回 2（第一个 >= 5 的位置）
bisect.bisect_right(arr, 5)  # 返回 3（第一个 >  5 的位置）

# 查找是否存在
pos = bisect.bisect_left(arr, target)
found = pos < len(arr) and arr[pos] == target
```

### 3. 本题与 LeetCode 74 的区别

| 题目 | 矩阵性质 | 推荐算法 |
|---|---|---|
| LeetCode 74（搜索二维矩阵） | 每行末尾 < 下行开头，整体有序 | 当成一维数组做二分，O(log mn) |
| **LeetCode 240（本题）** | 行列分别有序，整体不保证全局有序 | Z 形查找，O(m + n) |

LeetCode 74 的矩阵更强（全局有序），可以用更快的 O(log mn) 二分；  
本题矩阵较弱（仅行列各有序），Z 形查找是最优解。

### 4. 相关题目

| 题目 | 关联点 |
|---|---|
| LeetCode 74 | 搜索二维矩阵（全局有序，二分更优） |
| LeetCode 378 | 有序矩阵中第 K 小的元素（同样利用行列有序） |
| LeetCode 668 | 乘法表中第 K 小的数（类似有序矩阵搜索） |
| LeetCode 875 | 爱吃香蕉的珂珂（二分答案的变体） |
