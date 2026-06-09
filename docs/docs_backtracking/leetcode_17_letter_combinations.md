# LeetCode 17 - 电话号码的字母组合（Letter Combinations of a Phone Number）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 17 |
| 难度 | 🟡 Medium |
| 标签 | 哈希表、字符串、回溯 |

给定仅含数字 `2-9` 的字符串，返回它能表示的所有字母组合（按九宫格电话键盘映射：2→abc, 3→def, …, 9→wxyz）。

> **核心本质**：一句话——**这是"多个集合做笛卡尔积"的回溯**。每个数字对应一个字母集合，要从每个集合里各取一个字母拼成字符串，枚举所有取法。回溯逐位决定当前数字取哪个字母，取到最后一位就得到一个完整组合。本质等价于多重嵌套循环，但层数由输入长度决定，故用递归。

**示例：**
```
输入：digits = "23"
输出：["ad","ae","af","bd","be","bf","cd","ce","cf"]
```

---

## 二、核心知识点突破

### 1. 数字到字母的映射表

固定的键盘映射，用字典存：

```python
mapping = {
    '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
    '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz',
}
```

### 2. 笛卡尔积 = 逐位选择

`"23"` 的组合 = `{a,b,c} × {d,e,f}` 的笛卡尔积。回溯时第 `idx` 层处理 `digits[idx]`，遍历它对应的每个字母，加入路径后递归到第 `idx+1` 层；当 `idx == len(digits)` 时路径已凑满，记录。

### 3. 组合数量

若各数字对应字母数为 $k_1, k_2, ...$，总组合数是它们的乘积，最坏（全是 7/9 这种 4 字母）为 $4^n$。

---

## 三、简单粗暴解法（次优解 / 迭代累积 或 itertools.product）

### 思路拆解

不用递归，**迭代地"滚雪球"**：从 `['']` 开始，每读一个数字，就把"已有的所有部分组合"分别拼上该数字对应的每个字母，生成新的一批。或者直接调 `itertools.product` 求笛卡尔积。

### Python3 代码

```python
from itertools import product
from typing import List


def letter_combinations_iter(digits: str) -> List[str]:
    if not digits:
        return []
    mapping = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
               '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}
    combos = ['']                         # 起始：一个空组合
    for d in digits:
        letters = mapping[d]
        combos = [prefix + ch for prefix in combos for ch in letters]
    return combos


def letter_combinations_product(digits: str) -> List[str]:
    if not digits:
        return []
    mapping = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
               '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}
    pools = [mapping[d] for d in digits]
    return [''.join(p) for p in product(*pools)]   # 笛卡尔积
```

### 瓶颈分析

迭代法和库函数都正确，时间也是 $O(\text{组合数} \times n)$（输出下界）。它们"次优"主要在于：

1. **迭代累积**每轮会**重建整个 combos 列表**，中间产生大量临时字符串拼接，常数开销略大。
2. **`itertools.product`** 在面试中常被视为"调库取巧"，且无法在生成过程中加入剪枝。

回溯版能逐字符就地拼接、便于剪枝和定制，是面试标准答案。不过迭代法思路清爽，工程里很常用。

---

## 四、最优解法思路（回溯，Python3）

### 人类思考过程

1. 用 `idx` 表示正在处理第几个数字。
2. 若 `idx` 到末尾，当前 `path` 就是一个完整组合，记录。
3. 否则取出 `digits[idx]` 对应字母串，逐个字母加入 path、递归 `idx+1`、再撤销。

### 代码

```python
from typing import List


def letter_combinations(digits: str) -> List[str]:
    if not digits:                        # 空串无组合
        return []
    mapping = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
               '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}
    res: List[str] = []
    path: List[str] = []

    def backtrack(idx: int):
        if idx == len(digits):            # 凑满一个组合
            res.append(''.join(path))
            return
        for ch in mapping[digits[idx]]:   # 当前数字的每个候选字母
            path.append(ch)               # 选择
            backtrack(idx + 1)            # 处理下一位
            path.pop()                    # 撤销

    backtrack(0)
    return res
```

### 思路小结

`idx` 驱动"处理到第几位"，每层遍历该数字的字母集合做笛卡尔积，凑满即记录。标准回溯骨架。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(4^n \times n)$ | n=digits 长度，最坏每位 4 个字母共 $4^n$ 个组合，每个拼接 $O(n)$。 |
| **空间** | $O(n)$ | 递归栈 + path 深度为 n（不计结果数组）。 |

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **空输入**：`digits == ""` 必须返回 `[]`，而不是 `[""]`。这是最常见的 off 错。
2. **映射表写错**：7 对应 `pqrs`（4 个）、9 对应 `wxyz`（4 个），其余多为 3 个，别漏字母。
3. **题目保证只含 2-9**：无需处理 0、1（无字母）；若需健壮性可跳过。
4. **结果拼接**：用 `''.join(path)`，别在递归里反复字符串相加。

### 🔍 面试官可能的追问（Follow-up）

1. **「回溯 vs 迭代累积，怎么选？」**
   → 需要剪枝或就地操作用回溯；纯笛卡尔积、代码极简用迭代/`itertools.product`。

2. **「如果某些数字组合需要过滤（如只保留是合法单词的）？」**
   → 回溯天然支持：在拼接过程中用 Trie 前缀剪枝，提前砍掉不可能成词的分支。

3. **「组合数量可能爆炸，如何流式产出而非一次性全存？」**
   → 把回溯改写为生成器 `yield`，按需产出，省内存。

### 🔗 关联题目

- **LeetCode 46** 全排列（见 `leetcode_46_permutations.md`）
- **LeetCode 22** 括号生成（见 `leetcode_22_generate_parentheses.md`）
- **LeetCode 39** 组合总和（见 `leetcode_39_combination_sum.md`）
