# 常用矩阵生成方法参考手册

涵盖两种场景：
- **纯 Python**（刷题/不依赖第三方库）
- **NumPy**（数据处理/科学计算）

---

## 一、纯 Python 生成矩阵

### 1. 全零矩阵

```python
rows, cols = 3, 4

matrix = [[0] * cols for _ in range(rows)]
print(matrix)
# [[0, 0, 0, 0],
#  [0, 0, 0, 0],
#  [0, 0, 0, 0]]
```

> **常见错误：** 不要用 `[[0] * cols] * rows`，这会让所有行指向同一个列表对象，修改一行会影响所有行。
>
> ```python
> # 错误写法
> bad = [[0] * 4] * 3
> bad[0][0] = 9
> print(bad)  # [[9,0,0,0],[9,0,0,0],[9,0,0,0]] ← 三行都被改了
>
> # 正确写法（列表推导式）
> good = [[0] * 4 for _ in range(3)]
> good[0][0] = 9
> print(good) # [[9,0,0,0],[0,0,0,0],[0,0,0,0]] ← 只改了第一行
> ```

---

### 2. 全一矩阵

```python
rows, cols = 3, 4

matrix = [[1] * cols for _ in range(rows)]
print(matrix)
# [[1, 1, 1, 1],
#  [1, 1, 1, 1],
#  [1, 1, 1, 1]]
```

---

### 3. 单位矩阵（对角线为 1，其余为 0）

```python
n = 4

matrix = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
print(matrix)
# [[1, 0, 0, 0],
#  [0, 1, 0, 0],
#  [0, 0, 1, 0],
#  [0, 0, 0, 1]]
```

---

### 4. 填充指定值的矩阵

```python
rows, cols, val = 3, 4, 7

matrix = [[val] * cols for _ in range(rows)]
print(matrix)
# [[7, 7, 7, 7],
#  [7, 7, 7, 7],
#  [7, 7, 7, 7]]
```

---

### 5. 顺序填充矩阵（按行从 1 开始）

```python
rows, cols = 3, 4

matrix = [[i * cols + j + 1 for j in range(cols)] for i in range(rows)]
print(matrix)
# [[ 1,  2,  3,  4],
#  [ 5,  6,  7,  8],
#  [ 9, 10, 11, 12]]
```

---

### 6. 用 `False` / `True` 初始化的布尔矩阵（常用于 visited 数组）

```python
rows, cols = 3, 4

visited = [[False] * cols for _ in range(rows)]
print(visited)
# [[False, False, False, False],
#  [False, False, False, False],
#  [False, False, False, False]]
```

---

### 7. 无穷大矩阵（常用于 DP 初始化）

```python
rows, cols = 3, 4

matrix = [[float('inf')] * cols for _ in range(rows)]
print(matrix)
# [[inf, inf, inf, inf],
#  [inf, inf, inf, inf],
#  [inf, inf, inf, inf]]
```

---

### 8. 从已知列表构建矩阵（一维转二维）

```python
data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
rows, cols = 3, 4

matrix = [data[i * cols:(i + 1) * cols] for i in range(rows)]
print(matrix)
# [[1, 2, 3, 4],
#  [5, 6, 7, 8],
#  [9, 10, 11, 12]]
```

---

### 9. 转置矩阵

```python
matrix = [[1, 2, 3],
          [4, 5, 6]]

# 方法一：列表推导式
transposed = [[matrix[i][j] for i in range(len(matrix))] for j in range(len(matrix[0]))]

# 方法二：zip（更简洁）
transposed = [list(row) for row in zip(*matrix)]

print(transposed)
# [[1, 4],
#  [2, 5],
#  [3, 6]]
```

---

## 二、NumPy 生成矩阵

> 使用前需安装：`pip install numpy`
> 导入：`import numpy as np`

---

### 1. 全零矩阵

```python
import numpy as np

matrix = np.zeros((3, 4))
print(matrix)
# [[0. 0. 0. 0.]
#  [0. 0. 0. 0.]
#  [0. 0. 0. 0.]]

# 整数类型
matrix = np.zeros((3, 4), dtype=int)
```

---

### 2. 全一矩阵

```python
matrix = np.ones((3, 4))
# [[1. 1. 1. 1.]
#  [1. 1. 1. 1.]
#  [1. 1. 1. 1.]]
```

---

### 3. 填充指定值

```python
matrix = np.full((3, 4), 7)
# [[7 7 7 7]
#  [7 7 7 7]
#  [7 7 7 7]]

matrix = np.full((3, 4), float('inf'))   # 无穷大矩阵
```

---

### 4. 单位矩阵

```python
matrix = np.eye(4, dtype=int)
# [[1 0 0 0]
#  [0 1 0 0]
#  [0 0 1 0]
#  [0 0 0 1]]
```

---

### 5. 顺序填充矩阵

```python
# arange + reshape
matrix = np.arange(1, 13).reshape(3, 4)
# [[ 1  2  3  4]
#  [ 5  6  7  8]
#  [ 9 10 11 12]]
```

---

### 6. 随机矩阵

```python
# 随机浮点数（0 到 1）
matrix = np.random.rand(3, 4)

# 随机整数（low 到 high-1）
matrix = np.random.randint(0, 10, size=(3, 4))
# 例如：
# [[3 7 1 4]
#  [9 2 6 0]
#  [5 8 3 7]]

# 固定随机种子（保证每次结果相同，便于调试）
np.random.seed(42)
matrix = np.random.randint(0, 10, size=(3, 4))
```

---

### 7. 对角矩阵

```python
# 从一维数组生成对角矩阵
diag_values = [1, 2, 3, 4]
matrix = np.diag(diag_values)
# [[1 0 0 0]
#  [0 2 0 0]
#  [0 0 3 0]
#  [0 0 0 4]]
```

---

### 8. 转置矩阵

```python
matrix = np.array([[1, 2, 3],
                   [4, 5, 6]])

transposed = matrix.T
# [[1 4]
#  [2 5]
#  [3 6]]
```

---

### 9. 形状变换

```python
matrix = np.arange(12)        # [0, 1, 2, ..., 11]
m1 = matrix.reshape(3, 4)     # 3行4列
m2 = matrix.reshape(4, 3)     # 4行3列
m3 = matrix.reshape(2, 2, 3)  # 三维数组
m4 = m1.flatten()             # 还原成一维 [0,1,2,...,11]
```

---

## 三、纯 Python vs NumPy 对比

| 功能 | 纯 Python | NumPy |
|------|-----------|-------|
| 全零矩阵 | `[[0]*cols for _ in range(rows)]` | `np.zeros((rows, cols))` |
| 全一矩阵 | `[[1]*cols for _ in range(rows)]` | `np.ones((rows, cols))` |
| 指定值 | `[[v]*cols for _ in range(rows)]` | `np.full((rows, cols), v)` |
| 单位矩阵 | 条件表达式列表推导 | `np.eye(n)` |
| 顺序填充 | 索引计算列表推导 | `np.arange(n).reshape(r, c)` |
| 随机矩阵 | `random` 模块手动构建 | `np.random.randint(...)` |
| 转置 | `zip(*matrix)` | `matrix.T` |
| 适用场景 | 刷题、无依赖环境 | 数据处理、科学计算 |

---

## 四、刷题常用模板速查

```python
# DP 表格（全零）
dp = [[0] * (n + 1) for _ in range(m + 1)]

# DP 表格（无穷大，求最小值时用）
dp = [[float('inf')] * (n + 1) for _ in range(m + 1)]

# 访问标记（BFS/DFS）
visited = [[False] * cols for _ in range(rows)]

# 统计矩阵（全零）
count = [[0] * cols for _ in range(rows)]

# 拷贝矩阵（避免原地修改影响结果）
copy = [row[:] for row in matrix]
```
