# LeetCode 22 - 括号生成（Generate Parentheses）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 22 |
| 难度 | 🟡 Medium |
| 标签 | 字符串、动态规划、回溯 |

给定 `n` 对括号，生成所有**有效**（合法配对）的括号组合。

> **核心本质**：一句话——**回溯逐位放 `(` 或 `)`，靠两条约束保证只生成合法串**。约束：① 左括号数不超过 n 才能放 `(`；② 右括号数小于左括号数才能放 `)`（否则会出现 `)` 没有匹配的 `(`）。这是"带可行性剪枝的回溯"——不是先生成所有串再筛，而是**从根上就只走合法分支**。

**示例：**
```
输入：n = 3
输出：["((()))","(()())","(())()","()(())","()()()"]
```

---

## 二、核心知识点突破

### 1. 合法括号串的充要条件

一个括号串合法 ⟺ ① 左右括号数量相等（各 n 个）；② 任意前缀中，**左括号数 ≥ 右括号数**（任何时刻"已出现的 `)` 不能超过 `(`"）。

### 2. 两个计数器驱动剪枝

回溯时维护 `open`（已放左括号数）和 `close`（已放右括号数）：
- **能放 `(`**：当 `open < n`。
- **能放 `)`**：当 `close < open`（保证不超过已有左括号）。
- **完成**：当 `open == close == n`，得到一个合法串。

这两条约束直接在生成时杜绝非法串，无需事后验证。

### 3. 卡特兰数

合法组合的数量是第 n 个**卡特兰数** $C_n = \frac{1}{n+1}\binom{2n}{n}$，增长约 $4^n / n^{1.5}$。这是输出规模，决定了时间下界。

---

## 三、简单粗暴解法（次优解 / 枚举所有串再校验）

### 思路拆解

最暴力的思路：**生成全部 $2^{2n}$ 个长度为 2n 的 `(`/`)` 字符串**（每位两种选择），然后逐个用"栈/计数器"校验是否合法，保留合法的。完全不剪枝，先全生成后过滤。

### Python3 代码

```python
from typing import List


def generate_parenthesis_naive(n: int) -> List[str]:
    res: List[str] = []

    def is_valid(s: str) -> bool:
        bal = 0
        for ch in s:
            bal += 1 if ch == '(' else -1
            if bal < 0:                   # 右括号多了，非法
                return False
        return bal == 0                   # 左右相等才合法

    def gen(path: List[str]):
        if len(path) == 2 * n:            # 凑满 2n 个字符
            s = ''.join(path)
            if is_valid(s):               # 事后校验
                res.append(s)
            return
        for ch in '()':                   # 每位无脑试 ( 和 )
            path.append(ch)
            gen(path)
            path.pop()

    gen([])
    return res
```

### 瓶颈分析

它生成了全部 $2^{2n} = 4^n$ 个候选串，而合法的只有卡特兰数 $\approx 4^n/n^{1.5}$ 个，**绝大多数生成后被丢弃**，外加每个还要 $O(n)$ 校验，整体 $O(n \cdot 4^n)$，浪费严重。最优解把"合法性"作为剪枝条件**前置**到生成过程，根本不产生非法串，效率天差地别。

---

## 四、最优解法思路（带剪枝回溯，Python3）

### 人类思考过程

1. 维护已用的左括号 `open`、右括号 `close`。
2. 只要 `open < n` 就可以放 `(`，放完递归。
3. 只要 `close < open` 就可以放 `)`，放完递归。
4. 当两者都等于 n，拼成一个合法串记录。

### 代码

```python
from typing import List


def generate_parenthesis(n: int) -> List[str]:
    res: List[str] = []
    path: List[str] = []

    def backtrack(open_cnt: int, close_cnt: int):
        if open_cnt == n and close_cnt == n:   # 凑齐 n 对
            res.append(''.join(path))
            return
        if open_cnt < n:                       # 还能放左括号
            path.append('(')
            backtrack(open_cnt + 1, close_cnt)
            path.pop()
        if close_cnt < open_cnt:               # 右括号不能超过左括号
            path.append(')')
            backtrack(open_cnt, close_cnt + 1)
            path.pop()

    backtrack(0, 0)
    return res
```

### 思路小结

两个 `if` 即两条可行性剪枝，确保每一步都让串保持"可扩展为合法"。决策树上的每个叶子都是合法解，没有一次浪费。

---

## 五、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O\left(\frac{4^n}{\sqrt{n}}\right)$ | 输出为第 n 个卡特兰数个串，每个长 2n。这是答案规模本身。 |
| **空间** | $O(n)$ | 递归栈与 path 深度为 2n（不计结果数组）。 |

> **对比暴力 $O(n \cdot 4^n)$**：前置剪枝避免生成 + 校验大量非法串，常数和实际工作量大幅下降。

---

## 六、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **剪枝条件写反**：放 `)` 的条件是 `close < open`，不是 `close < n`。写成 `close < n` 会生成 `())(` 等非法串。
2. **`n = 0`**：返回 `[""]`（一个空串）还是 `[]`？LeetCode 约定 `n≥1`，但若 n=0 一般返回 `[""]`。
3. **深拷贝**：用 `''.join(path)` 生成新字符串，天然是快照，无引用问题。
4. **终止判断**：用 `open==n and close==n` 或等价的 `len(path)==2n`。

### 🔍 面试官可能的追问（Follow-up）

1. **「能否用动态规划生成？」**
   → 可以：`dp[i]` = i 对括号的所有合法串，递推 `dp[i] = "(" + dp[j] + ")" + dp[i-1-j]`（枚举第一个括号内含 j 对）。本质是卡特兰数的分治结构。

2. **「给定一个串，判断是否合法 / 求最少添加几个括号使其合法？」**
   → 用计数器/栈线性扫描（LeetCode 921、20 题思路）。

3. **「为什么剪枝后每个叶子都合法？」**
   → 两条约束分别保证"前缀左≥右"和"总数相等"，恰是合法的充要条件。

### 🔗 关联题目

- **LeetCode 20** 有效的括号（栈校验，见 `docs_stack/leetcode_20_valid_parentheses.md`）
- **LeetCode 46** 全排列（回溯模板，见 `leetcode_46_permutations.md`）
- **LeetCode 32** 最长有效括号（DP，见 `docs_dp/leetcode_32_longest_valid_parentheses.md`）
