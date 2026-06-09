# Python `for` 循环中 `break` 与 `continue` 详解

> 重点：单层循环的基本用法，以及**多层嵌套循环**中容易踩坑的地方。

---

## 1. 一句话总览

| 关键字 | 作用 | 影响范围 |
| --- | --- | --- |
| `break` | **终止**循环，跳出整个循环体 | **只跳出它所在的那一层循环** |
| `continue` | **跳过本次迭代**剩余的代码，直接进入下一次迭代 | **只作用于它所在的那一层循环** |

> 核心结论：在多层嵌套循环里，`break` 和 `continue` **永远只影响离它最近的那一层 `for` / `while`**，不会一次跳出多层。

---

## 2. 单层循环：基础用法

### 2.1 `break` —— 找到就停

```python
nums = [3, 1, 4, 1, 5, 9, 2, 6]
target = 5

for x in nums:
    if x == target:
        print("找到了:", x)
        break          # 找到目标，没必要继续，跳出循环
    print("检查:", x)
```

输出：

```
检查: 3
检查: 1
检查: 4
检查: 1
找到了: 5
```

注意 `5` 之后的 `9, 2, 6` 完全没有被遍历 —— 循环被 `break` 提前结束了。

### 2.2 `continue` —— 跳过不感兴趣的元素

```python
nums = [1, 2, 3, 4, 5, 6]

for x in nums:
    if x % 2 == 0:     # 偶数
        continue       # 跳过偶数，本次迭代后面的代码不执行
    print("奇数:", x)
```

输出：

```
奇数: 1
奇数: 3
奇数: 5
```

`continue` 之后的 `print` 对偶数不会执行，但循环本身没有结束，继续遍历下一个元素。

### 2.3 一图理清两者区别

```
for x in 序列:
    ┌─────────────────────────┐
    │  ... 前面的代码 ...      │
    │                         │
    │  continue ──────────────┼──► 跳回循环顶部，取下一个 x
    │                         │
    │  ... 后面的代码 ...      │
    │                         │
    │  break ─────────────────┼──► 直接跳出整个 for，去执行循环后面的语句
    └─────────────────────────┘
循环结束后的代码
```

---

## 3. 多层嵌套循环：重点！

### 3.1 `break` 只跳出**内层**

```python
for i in range(3):          # 外层
    for j in range(3):      # 内层
        if j == 1:
            break           # 只跳出内层 for j
        print(f"i={i}, j={j}")
```

输出：

```
i=0, j=0
i=1, j=0
i=2, j=0
```

分析：每当 `j == 1`，`break` 跳出**内层**循环，回到**外层**，`i` 加 1，内层又从 `j=0` 重新开始。所以外层的 3 次迭代都正常执行了。

> 这正是你之前那段矩阵搜索代码的情况：`break` 结束当前行的扫描，外层换到下一行继续。

### 3.2 `continue` 只作用于**内层**

```python
for i in range(3):
    for j in range(3):
        if j == 1:
            continue        # 跳过 j==1 这一次，继续内层下一个 j
        print(f"i={i}, j={j}")
```

输出：

```
i=0, j=0
i=0, j=2
i=1, j=0
i=1, j=2
i=2, j=0
i=2, j=2
```

可以看到 `j=1` 被整齐地跳过了，但内层循环没有中断，`j=2` 照常执行。

---

## 4. 如何「一次跳出多层循环」？

`break` 做不到一次跳两层，常见有三种正确做法。

### 方法一：用标志位（flag）

```python
matrix = [
    [1,  4,  7],
    [8,  9,  11],
    [12, 13, 15],
]
target = 9

found = False
for row in matrix:
    for x in row:
        if x == target:
            found = True
            break          # 跳出内层
    if found:
        break              # 外层根据 flag 再跳一次
print("找到了" if found else "没找到")
```

### 方法二：把循环封装成函数，用 `return` 直接返回（推荐）

`return` 能从任意深度的循环里**直接退出整个函数**，最干净。

```python
def search(matrix, target):
    for row in matrix:
        for x in row:
            if x == target:
                return True     # 一步到位，跳出所有层
    return False

print(search(matrix, 9))   # True
```

### 方法三：`for ... else` 配合 `break`

`for` 循环可以带 `else`：**只有当循环正常结束（没有被 `break`）时，`else` 才执行**。

```python
for row in matrix:
    for x in row:
        if x == target:
            print("找到:", x)
            break
    else:
        continue        # 内层没 break（没找到），继续外层下一行
    break               # 内层 break 过了（找到了），外层也 break
```

> 这个写法很巧妙但可读性一般，实际项目里更推荐**方法二（函数 + return）**。

---

## 5. `continue` 在多层循环中的实用例子

打印一个矩阵中所有非零元素的坐标，跳过 0：

```python
matrix = [
    [0, 2, 0],
    [3, 0, 5],
]

for i in range(len(matrix)):
    for j in range(len(matrix[0])):
        if matrix[i][j] == 0:
            continue                 # 跳过 0，只处理内层当前这一个
        print(f"({i},{j}) = {matrix[i][j]}")
```

输出：

```
(0,1) = 2
(1,0) = 3
(1,2) = 5
```

---

## 6. 常见易错点小结

1. **误以为 `break` 能跳出所有层** —— 它只跳一层，要跳多层用 `return` 或 flag。
2. **`continue` 不会结束循环** —— 它只是跳过本次迭代剩下的代码，循环继续。
3. **`break` / `continue` 后面的代码不会执行** —— 写在它们后面的同级语句是「死代码」。
4. **`while` 循环里用 `continue` 要小心** —— 如果计数器更新写在 `continue` 后面，可能造成死循环：

   ```python
   i = 0
   while i < 5:
       if i == 2:
           continue      # ❌ i 永远停在 2，死循环！
       print(i)
       i += 1            # 这行被 continue 跳过了
   ```

   正确做法是确保更新逻辑在 `continue` 之前执行。

---

## 7. 速查表

| 需求 | 用法 |
| --- | --- |
| 满足条件就结束当前层循环 | `break` |
| 满足条件就跳过当前这一项 | `continue` |
| 从嵌套循环里一次性退出整个函数 | 封装成函数 + `return` |
| 跳出多层循环但不退出函数 | flag 标志位 / `for-else` |
| 循环「没有被 break」时做收尾 | `for ... else:` |
