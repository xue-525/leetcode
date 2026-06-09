# LeetCode 438 - 找到字符串中所有字母异位词（Find All Anagrams in a String）

## 一、题目概览

| 项目 | 内容 |
|------|------|
| 题号 | 438 |
| 难度 | 🟡 Medium |
| 标签 | 哈希表、字符串、滑动窗口 |

给定字符串 `s` 和 `p`，找出 `s` 中所有 `p` 的**字母异位词**子串，返回它们的**起始下标**。异位词 = 字母种类与数量完全相同、仅顺序不同。

> **核心本质**：异位词的判定标准就是**词频（每个字母出现几次）完全一致**，与顺序无关。而"在 `s` 中找长度恒等于 `len(p)` 的子串"是典型的**定长滑动窗口**。所以本题 = **定长窗口右滑 + 比较窗口词频与 `p` 词频**。难点不在思路，而在**让窗口每滑动一步只做 O(1) 的增量更新**，而不是每个位置都重新统计。

**示例：**
```
输入：s = "cbaebabacd", p = "abc"
输出：[0, 6]        （"cba" 在 0、"bac" 在 6，都是 "abc" 的异位词）
```

---

## 二、核心知识点突破

### 1. 异位词 ⇔ 词频相同

判断两个等长字符串是否互为异位词，最稳的特征是**词频向量相等**：26 个字母各自出现几次，一一对应。本题就是在 `s` 上滑动一个长度为 `m = len(p)` 的窗口，不断比对"窗口词频"是否等于"`p` 的词频"。

### 2. 定长窗口 vs 变长窗口

与 [[leetcode_3_longest_substring_without_repeating]] 的**变长**窗口不同，本题窗口长度**恒为 `m`**：

- 窗口每右移一格 → **右边进一个新字符，左边出一个旧字符**，长度不变；
- 这种"一进一出"让每步更新都是 $O(1)$。

### 3. 增量维护，拒绝重复统计

朴素做法是对每个起点都重新数一遍窗口的 26 个字母，$O(n \cdot m)$。优化关键：**复用上一窗口的统计结果**——滑动时只动两个字符：

```
window[s[right]]   += 1     # 新进入窗口的字符 +1
window[s[right-m]] -= 1     # 滑出窗口的字符 -1
```

其余字符的计数原封不动，于是每步只 $O(1)$ 更新 + 一次词频比较。

### 4. Counter 比较的小陷阱：归零必须删除

Python 的 `Counter` 在做 `==` 比较时，**值为 0 的键也会参与**，导致 `Counter({'a':1,'b':0})` ≠ `Counter({'a':1})`。所以某字符计数减到 0 时要 `del` 掉它，窗口 Counter 才能和 `need` 干净地相等：

```python
window[left_char] -= 1
if window[left_char] == 0:
    del window[left_char]
```

> 这是用 `Counter == Counter` 写法时最隐蔽的 bug，不删 0 项会导致永远匹配不上。

---

## 三、最优解法思路（Python3）

### 人类思考过程 → 代码逻辑

1. 若 `len(s) < len(p)`，不可能有解，返回 `[]`。
2. `need = Counter(p)`；先统计第一个窗口 `window = Counter(s[:m])`，相等则记下标 0。
3. 从 `right = m` 开始滑动：右进 `s[right]`、左出 `s[right-m]`，归零即删；每步比较 `window == need`，相等则记录左端下标 `right-m+1`。

### 代码

```python
from collections import Counter
from typing import List


def find_anagrams(s: str, p: str) -> List[int]:
    n, m = len(s), len(p)
    if n < m:
        return []

    need = Counter(p)               # p 的目标词频
    window = Counter(s[:m])         # 第一个长度为 m 的窗口词频
    res = []

    if window == need:              # 先判断初始窗口
        res.append(0)

    for right in range(m, n):       # 窗口整体右滑
        window[s[right]] += 1       # 新字符进窗口
        left_char = s[right - m]    # 即将滑出窗口的字符
        window[left_char] -= 1
        if window[left_char] == 0:  # 计数归零必须删除，否则 == 比较不相等
            del window[left_char]
        if window == need:
            res.append(right - m + 1)  # 当前窗口左端下标

    return res
```

---

## 四、复杂度深度剖析

| 维度 | 复杂度 | 解释 |
|------|--------|------|
| **时间** | $O(n)$ | 窗口滑动 `n - m` 步，每步 $O(1)$ 增量更新。`window == need` 的比较涉及至多 26 个键，是**常数级** $O(\lvert\Sigma\rvert)=O(26)=O(1)$，故总体 $O(n)$。 |
| **空间** | $O(1)$ | `need` 与 `window` 两个 Counter 的键数被字母表大小 26 限制，与 `n` 无关，是常数空间。 |

> 若把"每步比较两个 Counter"误算成 $O(m)$，会得到 $O(n\cdot m)$。正确认识是字母表大小固定（26），比较为常数，全程 $O(n)$。
>
> **进一步优化**：可用一个 `match` 变量记录"当前有多少个字母的计数已匹配"，把每步的 Counter 比较也省成 $O(1)$ 的增量判断，常数更小。

---

## 五、面试官避坑指南

### ⚠️ 易写挂的 Edge Cases

1. **`s` 比 `p` 短**：`s="a", p="ab"` 返回 `[]`。务必先判 `n < m`，否则 `s[:m]` 与后续逻辑会出错。
2. **Counter 0 项未删除**：减到 0 不 `del` 会导致 `window == need` 永远不成立——本题最隐蔽的坑。
3. **遗漏初始窗口**：循环从 `right=m` 起，下标 0 的窗口要在循环**前**单独判断，否则漏掉开头的匹配。
4. **重叠匹配**：异位词子串允许重叠，如 `s="abab", p="ab"` 应返回 `[0,1,2]`，定长滑窗天然处理，不要去重。
5. **空 `p`**：题目通常保证 `p` 非空；若需健壮，可约定空 `p` 返回 `[]` 或所有下标，按面试官口径处理。

### 🔍 面试官可能的追问（Follow-up）

1. **「把 Counter 比较也优化到 O(1) 怎么做？」**
   → 维护变量 `match` 表示已匹配的字母种类数。每次增量更新某字母计数时，判断它是否"恰好变得等于/不等于 need"，对应 `match±1`，当 `match == len(need)` 即匹配。省去整表比较。

2. **「LeetCode 567 字符串的排列怎么解？」**
   → 几乎同一道题：只需判断 `s` 中**是否存在**一个 `p` 的异位词（返回 bool），把"记录所有下标"改成"一旦匹配立即返回 True"即可。

3. **「升级到 LeetCode 76 最小覆盖子串呢？」**
   → 从定长窗口升级为**变长窗口**：右扩直到覆盖 `p` 的所有字符，再左缩求最小区间，是滑动窗口的 Hard 综合应用。

### 🔗 关联题目

- **LeetCode 3** 无重复字符的最长子串（变长滑动窗口，见 `leetcode_3_longest_substring_without_repeating.md`）
- **LeetCode 567** 字符串的排列（本题判存在性版）
- **LeetCode 49** 字母异位词分组（异位词 + 哈希分组，见 `49_group_anagrams.md`）
- **LeetCode 76** 最小覆盖子串（变长窗口 + 词频的 Hard 进阶）
