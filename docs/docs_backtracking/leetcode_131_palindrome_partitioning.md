# LeetCode 131 - 分割回文串（Palindrome Partitioning）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 131 |
| 难度 | 🟡 Medium |
| 标签 | 字符串、动态规划、回溯 |

给定字符串 `s`，将其分割成若干子串，使**每个子串都是回文串**。返回所有可能的分割方案。

> **核心本质**：一句话——**回溯枚举"在哪里切第一刀"，要求切出的第一段是回文，剩下的递归处理**。决策树的每一层决定"当前段的结束位置"，只有当 `s[start:end]` 是回文时才递归切剩余部分。本质是"组合型回溯 + 回文判断剪枝"，可用 DP 预处理回文表加速判断。

**示例：**
```
输入：s = "aab"
输出：[["a","a","b"], ["aa","b"]]
```

---

## 二、核心知识点突破

### 1. 切割点视角

把"分割"看成"在字符之间放隔板"。回溯时维护一个 `start` 指针，表示"当前段从 `start` 开始"。枚举段的结束位置 `end`（从 `start` 到末尾），若 `s[start:end+1]` 是回文，就把它加入路径，递归处理 `start = end+1` 的剩余部分。

### 2. 终止条件

当 `start == len(s)`，说明整个串都被切完且每段都是回文，记录当前路径快照。

### 3. 回文判断与剪枝

每次取子串 `s[start:end+1]` 判断是否回文。**只有回文才递归**——这是关键剪枝，把非回文分支直接砍掉。判断回文可用双指针 $O(len)$，或预处理 DP 表 $O(1)$ 查询。

### 4. DP 预处理回文表（优化）

`is_pal[i][j]` = `s[i..j]` 是否回文。递推：`s[i]==s[j] and (j-i<2 or is_pal[i+1][j-1])`。预处理 $O(n^2)$，之后每次判断 $O(1)$，避免回溯中重复判断同一子串。

---

## 三、简单粗暴解法（次优解 / 回溯 + 每次现场判回文）

### 思路拆解

最直接：回溯枚举切割点，每次都用双指针**当场判断** `s[start:end+1]` 是不是回文，是就递归。不做任何预处理。逻辑最简单、最好写。

### Python3 代码

```python
from typing import List


def partition_naive(s: str) -> List[List[str]]:
    res: List[List[str]] = []
    path: List[str] = []
    n = len(s)

    def is_pal(left: int, right: int) -> bool:
        while left < right:               # 双指针向中间夹
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True

    def backtrack(start: int):
        if start == n:                    # 切完整个串
            res.append(path[:])
            return
        for end in range(start, n):       # 枚举当前段结束位置
            if is_pal(start, end):        # 是回文才切这一刀
                path.append(s[start:end + 1])
                backtrack(end + 1)        # 处理剩余
                path.pop()                # 撤销

    backtrack(0)
    return res
```

### 瓶颈分析

完全正确，但**同一个子串可能在不同分支里被反复判断回文**。例如 `"aaaa"`，子串 `"aa"`、`"aaa"` 会在多条递归路径中重复计算回文性，每次 $O(len)$。当 s 含大量重复字符时，回文判断的重复开销累积可观。最优解用 **DP 表预处理**所有 `is_pal[i][j]`，把每次判断降到 $O(1)$，消除重复。

---

## 四、最优解法思路（DP 预处理 + 回溯，Python3）

### 人类思考过程

1. 先花 $O(n^2)$ 把所有子串是否回文算进 `is_pal[i][j]` 表。
2. 回溯切割时，判断 `s[start:end+1]` 回文只需 $O(1)$ 查表。
3. 其余回溯逻辑不变。

### 代码

```python
from typing import List


def partition(s: str) -> List[List[str]]:
    n = len(s)
    # is_pal[i][j]: s[i..j] 是否回文
    is_pal = [[False] * n for _ in range(n)]
    for i in range(n - 1, -1, -1):        # i 从右往左，保证 i+1 已算
        for j in range(i, n):
            if s[i] == s[j] and (j - i < 2 or is_pal[i + 1][j - 1]):
                is_pal[i][j] = True

    res: List[List[str]] = []
    path: List[str] = []

    def backtrack(start: int):
        if start == n:
            res.append(path[:])
            return
        for end in range(start, n):
            if is_pal[start][end]:        # O(1) 查表判回文
                path.append(s[start:end + 1])
                backtrack(end + 1)
                path.pop()

    backtrack(0)
    return res
```

### 思路小结

DP 表把回文判断从"每次 $O(len)$ 现算"变成"$O(1)$ 查表"，回溯框架不变。预处理一次性投入换取回溯中无数次 $O(1)$ 查询。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(n \times 2^n)$ | 最坏（如全相同字符）有 $2^{n-1}$ 种分割，每种构造耗 $O(n)$。回文判断经 DP 优化为 $O(1)$，不再是瓶颈。 |
| **空间** | $O(n^2)$ | DP 表 $O(n^2)$ + 递归栈/path $O(n)$（不计结果数组）。 |

> **对比现场判回文版**：DP 预处理消除了回溯中回文判断的重复计算；指数级的分割数量是问题本身的下界，无法避免。

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **单字符**：每个单字符都是回文，`"a"` → `[["a"]]`。
2. **空串**：返回 `[[]]`（一种空分割）。
3. **子串切片边界**：`s[start:end+1]`，注意 `end` 是含端下标，别漏 +1。
4. **DP 表填充顺序**：`i` 必须从大到小（或按长度递增），保证算 `is_pal[i][j]` 时 `is_pal[i+1][j-1]` 已就绪。
5. **深拷贝**：`res.append(path[:])`。

### 🔍 面试官可能的追问（Follow-up）

1. **「求最少分割次数使每段回文（LeetCode 132 分割回文串 II）？」**
   → 不再枚举所有方案，转为 DP：`dp[i]` = 前 i 个字符的最少分割次数，配合回文表，$O(n^2)$。

2. **「回溯里为什么必须先判回文再递归？」**
   → 这是剪枝核心：非回文的段不可能是合法分割的一部分，提前砍掉避免无效深入。

3. **「DP 预处理值得吗？」**
   → 当 s 较长且重复字符多时收益明显；s 很短时现场判也够快。

### 🔗 关联题目

- **LeetCode 132** 分割回文串 II（最少分割，DP）
- **LeetCode 5** 最长回文子串（回文 DP，见 `docs_dp_2d/leetcode_5_longest_palindromic_substring.md`）
- **LeetCode 78** 子集（组合型回溯，见 `leetcode_78_subsets.md`）
